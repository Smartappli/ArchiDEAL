"""Fail fast when a cross-component IoARR contract drifts."""

from __future__ import annotations

import json
from pathlib import Path
import sys

try:
    import yaml
except ImportError as exc:  # pragma: no cover - developer setup guard
    raise SystemExit("PyYAML is required: python -m pip install PyYAML") from exc


ROOT = Path(__file__).resolve().parent.parent
EXPECTED_COMPONENTS = {"IoARRIoT", "IoARRHost", "IoARRData", "IoARRInterface"}
EXPECTED_PREFIXES = {
    "/ioarrhost": "ioarrhost:8000",
    "/ioarriot": "ioarriot:8080",
    "/ioarrdata/core": "ioarrdata-core:7000",
    "/ioarrdata/gps": "ioarrdata-gps:7001",
    "/ioarrdata/sensor": "ioarrdata-sensor:7002",
}


def fail(message: str) -> None:
    raise AssertionError(message)


def networks(service: dict) -> set[str]:
    configured = service.get("networks", [])
    if isinstance(configured, dict):
        return set(configured)
    return set(configured)


def volume_targets(service: dict) -> set[str]:
    targets = set()
    for volume in service.get("volumes", []):
        if isinstance(volume, dict):
            target = volume.get("target")
        else:
            parts = str(volume).split(":")
            target = parts[1] if len(parts) > 1 else parts[0]
        if target:
            targets.add(target)
    return targets


def validate_postgres_services(path: Path) -> None:
    compose = yaml.safe_load(path.read_text(encoding="utf-8"))
    for service_name, service in compose.get("services", {}).items():
        image = service.get("image", "")
        if image.startswith("postgres:"):
            if not image.startswith("postgres:19."):
                fail(f"{path}: {service_name} must use PostgreSQL 19")
            if "/var/lib/postgresql/data" in volume_targets(service):
                fail(f"{path}: {service_name} must mount /var/lib/postgresql")


def validate_sources() -> None:
    lock = json.loads((ROOT / "sources.lock.json").read_text(encoding="utf-8"))
    components = lock.get("components", {})
    if set(components) != EXPECTED_COMPONENTS:
        fail(f"unexpected source set: {sorted(components)}")
    if lock.get("history_mode") != "snapshot":
        fail("the import history mode must remain explicit")
    if "https://github.com/Smartappli/DEALWebsite" not in lock.get(
        "excluded_repositories", [],
    ):
        fail("DEALWebsite exclusion is not recorded")

    for name, metadata in components.items():
        path = ROOT / metadata["path"]
        if not path.is_dir():
            fail(f"missing component directory: {path}")
        if (path / ".git").exists():
            fail(f"nested Git repository is forbidden: {path}")
        for required in ("README.md", "LICENSE"):
            if not (path / required).is_file():
                fail(f"{name} is missing {required}")
        for field in ("commit", "tree"):
            value = metadata.get(field, "")
            if len(value) != 40 or any(char not in "0123456789abcdef" for char in value):
                fail(f"invalid {name} {field} SHA")

    if (ROOT / "components" / "DEALWebsite").exists():
        fail("DEALWebsite must not be imported into IoARR")


def validate_compose() -> None:
    compose = yaml.safe_load((ROOT / "compose.yaml").read_text(encoding="utf-8"))
    services = compose["services"]
    required = {
        "kafka",
        "kafka-init",
        "vernemq",
        "mqtt-kafka-bridge",
        "ioarrdata-core",
        "ioarrdata-gps",
        "ioarrdata-sensor",
        "ioarrdata-gps-consumer",
        "ioarrdata-sensor-consumer",
        "ioarrhost",
        "ioarriot-registry-db",
        "ioarriot-registry-migrate",
        "ioarriot",
        "ioarrinterface",
        "apisix-etcd",
        "apisix",
        "apisix-bootstrap",
    }
    missing = required - set(services)
    if missing:
        fail(f"missing integration services: {sorted(missing)}")

    validate_postgres_services(ROOT / "compose.yaml")
    for service_name in (
        "ioarrdata-core-db",
        "ioarrdata-gps-db",
        "ioarrdata-sensor-db",
        "ioarriot-registry-db",
    ):
        if "/var/lib/postgresql" not in volume_targets(services[service_name]):
            fail(f"{service_name} must persist the PostgreSQL 19 cluster root")

    published = {name for name, service in services.items() if service.get("ports")}
    if published != {"apisix"}:
        fail(f"only APISIX may publish host ports, found: {sorted(published)}")
    apisix_port = str(services["apisix"]["ports"][0])
    if not apisix_port.startswith("127.0.0.1:") or not apisix_port.endswith(":9080"):
        fail("APISIX must bind its data-plane port to host loopback")

    expected_networks = {
        "mqtt-kafka-bridge": {"ingest", "event", "api"},
        "ioarrdata-gps-consumer": {"data", "event"},
        "ioarrdata-sensor-consumer": {"data", "event"},
        "ioarrhost": {"host", "api"},
        "ioarriot": {"api", "event", "ingest", "data"},
        "ioarriot-registry-migrate": {"data"},
        "ioarrinterface": {"edge"},
        "apisix": {"edge", "api", "host"},
    }
    for service_name, expected in expected_networks.items():
        actual = networks(services[service_name])
        if actual != expected:
            fail(f"{service_name} networks {sorted(actual)} != {sorted(expected)}")

    event_env = services["ioarrdata-gps-consumer"]["environment"]
    if event_env.get("IOARRDATA_KAFKA_BOOTSTRAP_SERVERS") != "kafka:9092":
        fail("IoARRData consumers must use the root Kafka DNS name")
    if event_env.get("IOARRDATA_GPS_KAFKA_TOPIC") != "raw.gps":
        fail("GPS topic contract drifted")
    sensor_env = services["ioarrdata-sensor-consumer"]["environment"]
    if sensor_env.get("IOARRDATA_SENSOR_KAFKA_TOPIC") != "raw.sensor":
        fail("Sensor topic contract drifted")

    ioarriot_env = services["ioarriot"]["environment"]
    if ioarriot_env.get("MANAGEMENT_CONSOLE_REQUIRED_COMPONENT_IDS") != (
        "vernemq,mqtt-kafka-bridge,kafka"
    ):
        fail("compact IoARRIoT health scope must require VerneMQ, the bridge and Kafka")
    if ioarriot_env.get("MQTT_KAFKA_BRIDGE_HEALTH_URL") != (
        "http://mqtt-kafka-bridge:8080/readyz"
    ):
        fail("compact IoARRIoT bridge health probe must use the bridge readiness endpoint")
    expected_registry = {
        "IOARRIOT_REGISTRY_DATABASE_HOST": "ioarriot-registry-db",
        "IOARRIOT_REGISTRY_DATABASE_NAME": "ioarriot_registry",
        "IOARRIOT_REGISTRY_DATABASE_USER": "ioarriot_registry",
        "IOARRIOT_REGISTRY_DATABASE_SSLMODE": "disable",
    }
    for name, expected in expected_registry.items():
        if ioarriot_env.get(name) != expected:
            fail(f"compact IoARRIoT registry setting {name} drifted")
    migration_dependencies = services["ioarriot-registry-migrate"].get("depends_on", {})
    if migration_dependencies.get("ioarriot-registry-db", {}).get("condition") != (
        "service_healthy"
    ):
        fail("IoARRIoT registry migrations must wait for PostgreSQL readiness")
    bridge_dependency = services["ioarriot"]["depends_on"].get("mqtt-kafka-bridge", {})
    if bridge_dependency.get("condition") != "service_healthy":
        fail("IoARRIoT readiness requires a healthy MQTT bridge")
    if services["ioarriot"].get("depends_on", {}).get(
        "ioarriot-registry-migrate", {}
    ).get("condition") != "service_completed_successfully":
        fail("IoARRIoT must start only after registry migrations complete")
    ioarriot_health = " ".join(services["ioarriot"]["healthcheck"]["test"])
    if "http://127.0.0.1:8080/readyz" not in ioarriot_health:
        fail("compact IoARRIoT healthcheck must include registry readiness")

    # This root stack is intentionally HTTP-only development infrastructure.
    # IoARRData entrypoints run `check --deploy` when DEBUG is false, which would
    # correctly reject the disabled SSL redirect and stop every API/consumer.
    for service_name in (
        "ioarrdata-core",
        "ioarrdata-gps",
        "ioarrdata-sensor",
        "ioarrdata-gps-consumer",
        "ioarrdata-sensor-consumer",
    ):
        environment = services[service_name]["environment"]
        if str(environment.get("DJANGO_DEBUG", "")).casefold() != "true":
            fail(f"{service_name} must remain in development mode in root Compose")

    bridge_health = services["mqtt-kafka-bridge"]["healthcheck"]["test"]
    expected_bridge_health = [
        "CMD",
        "/usr/local/bin/ioarriot-mqtt-kafka-bridge",
        "--healthcheck",
    ]
    if bridge_health != expected_bridge_health:
        fail("the Rust MQTT bridge must use its package-free readiness command")
    bridge_source = (
        ROOT / "components/IoARRIoT/mqtt-kafka-bridge/src/main.rs"
    ).read_text(encoding="utf-8")
    if 'b"GET /readyz HTTP/1.1' not in bridge_source:
        fail("the Rust MQTT bridge health command must check /readyz")
    smoke_script = (ROOT / "scripts/smoke-architecture.sh").read_text(
        encoding="utf-8"
    )
    if "mqtt-kafka-bridge --healthcheck" not in smoke_script:
        fail("the architecture smoke test must use the bridge health command")
    if "mqtt-kafka-bridge \\\n    wget" in smoke_script:
        fail("the architecture smoke test must not require wget in the bridge image")

    host_env = services["ioarrhost"]["environment"]
    if host_env.get("GITHUB_REPOSITORY") != "IoARR":
        fail("IoARRHost must discover the IoARR repository")
    if host_env.get("GITHUB_ALLOWED_REPOSITORIES") != "Smartappli/IoARR":
        fail("IoARRHost webhooks must be restricted to Smartappli/IoARR")


def validate_gateway() -> None:
    config = yaml.safe_load((ROOT / "deploy/apisix/config.yaml").read_text(encoding="utf-8"))
    deployment = config["deployment"]
    if deployment.get("role") != "traditional":
        fail("APISIX must use traditional mode for IoARRHost route PUTs")
    if deployment.get("role_traditional", {}).get("config_provider") != "etcd":
        fail("APISIX traditional mode must use etcd")
    if deployment.get("admin", {}).get("admin_listen", {}).get("port") != 9180:
        fail("unexpected APISIX Admin port")

    route_list = json.loads(
        (ROOT / "deploy/apisix/routes.json").read_text(encoding="utf-8"),
    )["routes"]
    routes = {route["uris"][0]: route for route in route_list}
    for prefix, upstream in EXPECTED_PREFIXES.items():
        route = routes.get(prefix)
        if route is None:
            fail(f"missing APISIX route for {prefix}")
        if route.get("uris") != [prefix, f"{prefix}/*"]:
            fail(f"route {prefix} must match exact and wildcard paths")
        rewrite = route.get("plugins", {}).get("proxy-rewrite", {})
        if rewrite.get("regex_uri", [None])[0] != f"^{prefix}/?(.*)$":
            fail(f"route {prefix} does not strip its prefix")
        if upstream not in route.get("upstream", {}).get("nodes", {}):
            fail(f"route {prefix} does not target {upstream}")

    ui = routes.get("/")
    if not ui or ui.get("priority", 0) >= 0:
        fail("the IoARRInterface catch-all route must have negative priority")

    host_service = (ROOT / "components/IoARRHost/apps/gateway/services.py").read_text(
        encoding="utf-8",
    )
    for token in ('"uris": [public_path, f"{public_path}/*"]', '"proxy-rewrite"'):
        if token not in host_service:
            fail("IoARRHost dynamic routes would overwrite the gateway contract")


def validate_component_compatibility() -> None:
    validate_postgres_services(ROOT / "components/IoARRData/docker-compose.yml")
    validate_postgres_services(ROOT / "components/IoARRIoT/docker-compose.yml")

    ioarrhost_dockerignore = (
        ROOT / "components/IoARRHost/.dockerignore"
    ).read_text(encoding="utf-8").splitlines()
    for sensitive_pattern in (".env", ".env.*", "secrets/", "*.pem", "*.key"):
        if sensitive_pattern not in ioarrhost_dockerignore:
            fail(f"IoARRHost Docker context must exclude {sensitive_pattern}")

    repository_manifests = sorted(
        (ROOT / "components/IoARRHost/manifests/repositories").glob("*.json"),
    )
    if [path.name for path in repository_manifests] != ["ioarr.json"]:
        fail("IoARRHost must expose one IoARR repository manifest")
    host_repository = json.loads(repository_manifests[0].read_text(encoding="utf-8"))
    if host_repository.get("repository_full_name") != "Smartappli/IoARR":
        fail("IoARRHost repository manifest still targets a legacy repository")

    pyflink = (ROOT / "components/IoARRIoT/flink/requirements-pyflink.txt").read_text(
        encoding="utf-8",
    )
    if "apache-flink==2.2.2" not in pyflink:
        fail("PyFlink must match the Flink 2.2.2 runtime")

    kafka_consumer = (ROOT / "components/IoARRData/ioarrdata_common/kafka.py").read_text(
        encoding="utf-8",
    )
    for token in ("SASL_SSL", "ssl_check_hostname", "sasl_plain_username"):
        if token not in kafka_consumer:
            fail(f"IoARRData Kafka security is missing {token}")

    registry = (
        ROOT / "components/IoARRInterface/src/config/moduleRegistry.ts"
    ).read_text(encoding="utf-8")
    for prefix in EXPECTED_PREFIXES:
        if prefix.startswith("/ioarrdata/") or prefix in {"/ioarrhost", "/ioarriot"}:
            if f'"{prefix}"' not in registry:
                fail(f"IoARRInterface is missing relative route {prefix}")


def main() -> None:
    validate_sources()
    validate_compose()
    validate_gateway()
    validate_component_compatibility()
    print("IoARR monorepo contracts are valid.")


if __name__ == "__main__":
    try:
        main()
    except (AssertionError, KeyError, TypeError, ValueError) as exc:
        print(f"validation failed: {exc}", file=sys.stderr)
        raise SystemExit(1) from exc
