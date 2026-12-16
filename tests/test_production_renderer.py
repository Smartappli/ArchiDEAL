from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
RENDERER = ROOT / "deploy/kubernetes/render.py"
EXAMPLE_VALUES = ROOT / "deploy/kubernetes/values.example.yaml"


def bash_executable() -> str | None:
    """Prefer Git Bash on Windows, where System32/bash.exe may be a WSL shim."""

    if os.name == "nt":
        git = shutil.which("git")
        if git:
            candidate = Path(git).resolve().parents[1] / "bin" / "bash.exe"
            if candidate.is_file():
                return str(candidate)
    return shutil.which("bash")


class ProductionRendererTests(unittest.TestCase):
    def render(
        self,
        output: Path,
        *arguments: str,
        values: Path = EXAMPLE_VALUES,
    ) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [
                sys.executable,
                str(RENDERER),
                "--values",
                str(values),
                "--output",
                str(output),
                *arguments,
            ],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )

    def assert_value_rejected(self, key: str, value: str, expected: str) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            temporary = Path(temporary_directory)
            values = yaml.safe_load(EXAMPLE_VALUES.read_text(encoding="utf-8"))
            values[key] = value
            values_path = temporary / "values.yaml"
            values_path.write_text(yaml.safe_dump(values), encoding="utf-8")
            result = self.render(
                temporary / "rendered",
                "--allow-example",
                values=values_path,
            )
        self.assertEqual(result.returncode, 2)
        self.assertIn(expected, result.stderr)

    def render_with_runtime_config(
        self,
        temporary: Path,
        updates: dict[str, str],
    ) -> subprocess.CompletedProcess[str]:
        kubernetes = temporary / "kubernetes"
        shutil.copytree(ROOT / "deploy/kubernetes", kubernetes)
        configuration = kubernetes / "base/configuration.yaml"
        documents = list(
            yaml.safe_load_all(configuration.read_text(encoding="utf-8")),
        )
        runtime_config = next(
            document
            for document in documents
            if isinstance(document, dict)
            and document.get("kind") == "ConfigMap"
            and document.get("metadata", {}).get("name") == "ioarr-runtime"
        )
        runtime_config["data"].update(updates)
        configuration.write_text(
            yaml.safe_dump_all(documents, sort_keys=False),
            encoding="utf-8",
        )
        return subprocess.run(
            [
                sys.executable,
                str(kubernetes / "render.py"),
                "--values",
                str(kubernetes / "values.example.yaml"),
                "--output",
                str(temporary / "rendered"),
                "--allow-example",
            ],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )

    def render_with_kubernetes_mutation(
        self,
        temporary: Path,
        relative_path: str,
        mutate,
    ) -> subprocess.CompletedProcess[str]:
        kubernetes = temporary / "kubernetes"
        shutil.copytree(ROOT / "deploy/kubernetes", kubernetes)
        manifest_path = kubernetes / relative_path
        documents = list(
            yaml.safe_load_all(manifest_path.read_text(encoding="utf-8")),
        )
        mutate(documents)
        manifest_path.write_text(
            yaml.safe_dump_all(documents, sort_keys=False),
            encoding="utf-8",
        )
        return subprocess.run(
            [
                sys.executable,
                str(kubernetes / "render.py"),
                "--values",
                str(kubernetes / "values.example.yaml"),
                "--output",
                str(temporary / "rendered"),
                "--allow-example",
            ],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )

    def test_example_overlay_renders_with_fail_closed_contracts(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            output = Path(temporary_directory) / "rendered"
            result = self.render(output, "--allow-example")
            self.assertEqual(result.returncode, 0, result.stderr)

            release_id = yaml.safe_load(EXAMPLE_VALUES.read_text(encoding="utf-8"))[
                "RELEASE_ID"
            ]

            documents = []
            for path in output.rglob("*.yaml"):
                documents.extend(
                    document
                    for document in yaml.safe_load_all(path.read_text(encoding="utf-8"))
                    if isinstance(document, dict)
                )

            by_kind_name = {
                (
                    document.get("kind"),
                    document.get("metadata", {}).get("name"),
                ): document
                for document in documents
            }
            self.assertIn(("Job", f"kafka-preflight-{release_id}"), by_kind_name)
            private_preflight = by_kind_name[("Job", f"network-preflight-{release_id}")]
            private_container = private_preflight["spec"]["template"]["spec"][
                "containers"
            ][0]
            self.assertEqual(
                private_container["command"],
                ["python", "/bootstrap/private_network_preflight.py"],
            )
            self.assertEqual(private_preflight["spec"]["backoffLimit"], 0)
            self.assertEqual(
                private_preflight["spec"]["template"]["spec"]["serviceAccountName"],
                "ioarr-preflight",
            )
            self.assertTrue(private_container["env"])
            self.assertTrue(
                all(
                    "value" in item and "valueFrom" not in item
                    for item in private_container["env"]
                )
            )
            self.assertNotIn("envFrom", private_container)
            self.assertNotIn(
                "volumes",
                private_preflight["spec"]["template"]["spec"],
            )
            synthetic = by_kind_name[("Job", f"production-smoke-{release_id}")]
            synthetic_container = synthetic["spec"]["template"]["spec"]["containers"][0]
            self.assertEqual(
                synthetic_container["command"],
                ["python", "-m", "management_console.synthetic_publish"],
            )
            synthetic_env = {item["name"]: item for item in synthetic_container["env"]}
            self.assertEqual(
                synthetic_env["MQTT_USERNAME"]["valueFrom"]["secretKeyRef"]["key"],
                "mqtt-smoke-username",
            )
            self.assertEqual(
                synthetic_env["MQTT_PASSWORD"]["valueFrom"]["secretKeyRef"]["key"],
                "mqtt-smoke-password",
            )
            self.assertEqual(
                synthetic_env["SMOKE_DEVICE_ID"]["value"],
                f"ioarr-smoke-{release_id}",
            )
            smoke_policy = by_kind_name[("NetworkPolicy", "production-smoke-egress")]
            self.assertEqual(
                {
                    port["port"]
                    for rule in smoke_policy["spec"]["egress"]
                    for port in rule["ports"]
                },
                {8883},
            )

            oauth = by_kind_name[("Deployment", "oauth2-proxy")]
            oauth_pod = oauth["spec"]["template"]["spec"]
            oauth_arguments = set(oauth_pod["containers"][0]["args"])
            self.assertTrue(
                {
                    "--skip-jwt-bearer-tokens=true",
                    "--bearer-token-login-fallback=false",
                    "--pass-authorization-header=false",
                    "--set-authorization-header=false",
                    "--pass-access-token=true",
                }.issubset(oauth_arguments)
            )
            self.assertEqual(
                {
                    argument
                    for argument in oauth_arguments
                    if argument.startswith("--skip-auth-route=")
                },
                {
                    "--skip-auth-route=POST=^/ioarrhost/api/gateway/github/webhook/$",
                },
            )
            valkey_validator = next(
                container
                for container in oauth_pod["initContainers"]
                if container["name"] == "validate-valkey-tls"
            )
            self.assertEqual(valkey_validator["command"], ["python", "-c"])
            self.assertIn(
                "cache_config(require_tls=True)",
                " ".join(valkey_validator["args"]),
            )
            self.assertEqual(
                valkey_validator["env"][0]["valueFrom"]["secretKeyRef"]["key"],
                "valkey-url",
            )
            runtime_secret_name = f"ioarr-runtime-secrets-{release_id}"
            runtime_controller_tls_secret_name = (
                f"ioarrhost-runtime-controller-tls-{release_id}"
            )
            self.assertEqual(
                valkey_validator["env"][0]["valueFrom"]["secretKeyRef"]["name"],
                runtime_secret_name,
            )

            ioarrhost_container = by_kind_name[("Deployment", "ioarrhost")]["spec"][
                "template"
            ]["spec"]["containers"][0]
            ioarrhost_env = {item["name"]: item for item in ioarrhost_container["env"]}
            self.assertEqual(
                ioarrhost_env["VALKEY_URL"]["valueFrom"]["secretKeyRef"]["key"],
                "valkey-url",
            )
            self.assertEqual(
                ioarrhost_env["VALKEY_URL"]["valueFrom"]["secretKeyRef"]["name"],
                runtime_secret_name,
            )

            runtime_external_secret = by_kind_name[
                ("ExternalSecret", runtime_secret_name)
            ]
            self.assertEqual(
                runtime_external_secret["spec"]["refreshPolicy"],
                "CreatedOnce",
            )
            self.assertNotIn("refreshInterval", runtime_external_secret["spec"])
            self.assertEqual(
                runtime_external_secret["spec"]["target"]["name"],
                runtime_secret_name,
            )
            self.assertEqual(
                runtime_external_secret["spec"]["target"]["template"]["metadata"][
                    "labels"
                ]["ioarr.io/release"],
                release_id,
            )
            runtime_controller_tls_external_secret = by_kind_name[
                ("ExternalSecret", runtime_controller_tls_secret_name)
            ]
            self.assertEqual(
                runtime_controller_tls_external_secret["metadata"]["labels"][
                    "ioarr.io/release"
                ],
                release_id,
            )
            self.assertEqual(
                runtime_controller_tls_external_secret["spec"]["target"]["name"],
                runtime_controller_tls_secret_name,
            )
            self.assertEqual(
                runtime_controller_tls_external_secret["spec"]["target"]["template"][
                    "type"
                ],
                "kubernetes.io/tls",
            )
            registry_external_secret = by_kind_name[
                ("ExternalSecret", "ioarr-registry-credentials")
            ]
            self.assertEqual(
                registry_external_secret["spec"]["refreshPolicy"],
                "Periodic",
            )
            self.assertEqual(
                registry_external_secret["spec"]["refreshInterval"],
                "1h",
            )

            ingress = by_kind_name[("Ingress", "ioarr")]
            annotations = ingress["metadata"]["annotations"]
            self.assertEqual(
                annotations["cert-manager.io/private-key-algorithm"], "ECDSA"
            )
            self.assertEqual(annotations["cert-manager.io/private-key-size"], "384")
            public_backends = {
                path["backend"]["service"]["name"]
                for rule in ingress["spec"]["rules"]
                for path in rule["http"]["paths"]
            }
            self.assertEqual(public_backends, {"oauth2-proxy"})

            apisix_routes = yaml.safe_load(
                by_kind_name[("ConfigMap", "apisix-bootstrap")]["data"]["routes.json"]
            )["routes"]
            for route in apisix_routes:
                self.assertEqual(
                    route["plugins"]["proxy-rewrite"]["headers"]["set"][
                        "X-Forwarded-Proto"
                    ],
                    "$http_x_forwarded_proto",
                    route["id"],
                )
            routes_by_id = {route["id"]: route for route in apisix_routes}
            for route_id in (
                "ioarr-ioarrhost",
                "ioarr-ioarriot",
                "ioarr-ioarrdata-core",
                "ioarr-ioarrdata-gps",
                "ioarr-ioarrdata-sensor",
            ):
                self.assertEqual(
                    routes_by_id[route_id]["plugins"]["proxy-rewrite"]["headers"][
                        "set"
                    ]["Authorization"],
                    "Bearer $http_x_forwarded_access_token",
                )

            apisix = by_kind_name[("Deployment", "apisix")]
            apisix_containers = {
                container["name"]: container
                for container in apisix["spec"]["template"]["spec"]["containers"]
            }
            self.assertEqual(
                apisix_containers["apisix"]["readinessProbe"]["httpGet"],
                {"path": "/readyz", "port": 9191},
            )
            self.assertEqual(
                apisix_containers["apisix-health"]["command"],
                ["python", "/bootstrap/health.py"],
            )
            self.assertEqual(
                apisix_containers["apisix-health"]["readinessProbe"]["httpGet"],
                {"path": "/readyz", "port": "health"},
            )

            console = by_kind_name[("Deployment", "ioarriot-console")]
            console_container = console["spec"]["template"]["spec"]["containers"][0]
            self.assertEqual(
                console_container["readinessProbe"]["httpGet"],
                {"path": "/readyz", "port": "http"},
            )
            console_env = {item["name"]: item for item in console_container["env"]}
            self.assertEqual(
                console_env["IOARRIOT_REGISTRY_DATABASE_PASSWORD"]["valueFrom"][
                    "secretKeyRef"
                ]["key"],
                "ioarriot-registry-database-password",
            )
            console_ca_items = {
                item["key"]
                for volume in console["spec"]["template"]["spec"]["volumes"]
                if volume["name"] == "ca"
                for item in volume["secret"]["items"]
            }
            self.assertIn("postgres-ca.crt", console_ca_items)

            ioarriot_registry_migration = by_kind_name[
                ("Job", f"ioarriot-registry-mig-{release_id}")
            ]
            registry_migration_container = ioarriot_registry_migration["spec"][
                "template"
            ]["spec"]["containers"][0]
            self.assertEqual(
                registry_migration_container["command"],
                ["python", "-m", "management_console.migrate"],
            )
            self.assertEqual(
                registry_migration_container["image"],
                console_container["image"],
            )
            registry_migration_env = {
                item["name"]: item for item in registry_migration_container["env"]
            }
            self.assertEqual(
                set(registry_migration_env),
                {
                    "IOARRIOT_REGISTRY_DATABASE_PASSWORD",
                    "IOARRIOT_REGISTRY_DATABASE_USER",
                    "IOARRIOT_REGISTRY_RUNTIME_DATABASE_USER",
                },
            )
            self.assertEqual(
                registry_migration_env["IOARRIOT_REGISTRY_DATABASE_USER"]["value"],
                "ioarriot_registry_migrator",
            )
            self.assertEqual(
                registry_migration_env["IOARRIOT_REGISTRY_RUNTIME_DATABASE_USER"][
                    "value"
                ],
                "ioarriot_registry_app",
            )
            self.assertEqual(
                registry_migration_env["IOARRIOT_REGISTRY_DATABASE_PASSWORD"][
                    "valueFrom"
                ]["secretKeyRef"]["key"],
                "ioarriot-registry-migration-database-password",
            )

            ioarrhost_migration = by_kind_name[
                (
                    "Job",
                    f"ioarrhost-migrate-{release_id}",
                )
            ]
            migration_env = {
                item["name"]: item
                for item in ioarrhost_migration["spec"]["template"]["spec"][
                    "containers"
                ][0]["env"]
            }
            self.assertEqual(
                set(migration_env),
                {"DJANGO_SETTINGS_MODULE", "IOARRHOST_DATABASE_PASSWORD"},
            )
            self.assertEqual(
                migration_env["DJANGO_SETTINGS_MODULE"]["value"],
                "ioarrhost.settings.migration",
            )

            runtime_config = by_kind_name[("ConfigMap", "ioarr-runtime")]["data"]
            self.assertEqual(
                runtime_config["IOARRIOT_REGISTRY_DATABASE_HOST"],
                "ioarriot-registry-postgres.example.invalid",
            )
            self.assertEqual(
                runtime_config["IOARRIOT_REGISTRY_DATABASE_SSLMODE"],
                "verify-full",
            )
            self.assertEqual(
                runtime_config["IOARRIOT_REGISTRY_DATABASE_USER"],
                "ioarriot_registry_app",
            )
            self.assertEqual(
                runtime_config["IOARRIOT_REGISTRY_DATABASE_SSLROOTCERT"],
                "/var/run/ioarr-ca/postgres-ca.crt",
            )
            self.assertEqual(
                runtime_config["MANAGEMENT_CONSOLE_OIDC_READ_ROLES"],
                "ioarr-production-readers",
            )
            self.assertEqual(
                runtime_config["MANAGEMENT_CONSOLE_OIDC_WRITE_ROLES"],
                "ioarr-production-admins",
            )
            self.assertEqual(
                runtime_config["MANAGEMENT_CONSOLE_OIDC_GROUPS_CLAIM"],
                "groups",
            )
            self.assertEqual(
                runtime_config["IOARRHOST_OIDC_READ_GROUPS"],
                "ioarr-production-readers",
            )
            self.assertEqual(
                runtime_config["IOARRHOST_OIDC_ADMIN_GROUPS"],
                "ioarr-production-admins",
            )
            self.assertEqual(
                runtime_config["IOARRHOST_OIDC_GROUPS_CLAIM"],
                "groups",
            )
            self.assertEqual(
                runtime_config["APISIX_ROUTE_ALLOWED_UPSTREAM_HOSTS"],
                "ioarrhost,ioarriot,ioarrdata-core,ioarrdata-gps,ioarrdata-sensor",
            )
            self.assertEqual(
                runtime_config["APISIX_ROUTE_ALLOWED_UPSTREAM_PORTS"],
                "7000,7001,7002,8000,8080",
            )
            self.assertEqual(
                runtime_config["APISIX_ROUTE_ALLOWED_UPSTREAMS"],
                "ioarrhost:8000,ioarriot:8080,ioarrdata-core:7000,"
                "ioarrdata-gps:7001,ioarrdata-sensor:7002",
            )

            runtime_secret_keys = {
                item["secretKey"]: item["remoteRef"]["key"]
                for item in runtime_external_secret["spec"]["data"]
            }
            self.assertEqual(
                runtime_secret_keys["ioarriot-registry-database-password"],
                "replace/ioarr/production/postgres/ioarriot-registry-password",
            )
            self.assertEqual(
                runtime_secret_keys["ioarriot-registry-migration-database-password"],
                "replace/ioarr/production/postgres/"
                "ioarriot-registry-migration-password",
            )

            service_accounts = [
                document
                for document in documents
                if document.get("kind") == "ServiceAccount"
            ]
            self.assertTrue(service_accounts)
            for account in service_accounts:
                self.assertIn(
                    {"name": "ioarr-registry-credentials"},
                    account.get("imagePullSecrets", []),
                )

            pod_owners = [
                document
                for document in documents
                if document.get("kind") in {"Deployment", "StatefulSet", "Job"}
            ]
            self.assertTrue(pod_owners)
            for workload in pod_owners:
                self.assertEqual(
                    workload["spec"]["template"]["spec"]["nodeSelector"],
                    {
                        "kubernetes.io/os": "linux",
                        "kubernetes.io/arch": "amd64",
                    },
                    workload["metadata"]["name"],
                )
                pod_spec = workload["spec"]["template"]["spec"]
                for container in [
                    *pod_spec.get("initContainers", []),
                    *pod_spec.get("containers", []),
                ]:
                    for environment in container.get("env", []):
                        secret_ref = environment.get("valueFrom", {}).get(
                            "secretKeyRef"
                        )
                        if secret_ref:
                            self.assertEqual(
                                secret_ref["name"],
                                runtime_secret_name,
                                f"{workload['metadata']['name']}/{container['name']}",
                            )
                for volume in pod_spec.get("volumes", []):
                    secret_name = volume.get("secret", {}).get("secretName")
                    if not secret_name or secret_name == runtime_secret_name:
                        continue
                    owner_name = workload["metadata"]["name"]
                    self.assertEqual(
                        secret_name,
                        runtime_controller_tls_secret_name,
                        f"{owner_name}/{volume['name']}",
                    )
                    self.assertIn(
                        owner_name,
                        {"ioarrhost-runtime-controller", "ioarrhost-runtime-worker"},
                    )
                    item_keys = {
                        item["key"] for item in volume["secret"].get("items", [])
                    }
                    expected_keys = (
                        {"tls.crt", "tls.key", "ca.crt"}
                        if owner_name == "ioarrhost-runtime-controller"
                        else {"ca.crt"}
                    )
                    self.assertEqual(item_keys, expected_keys)

            hpa_targets = {
                document["spec"]["scaleTargetRef"]["name"]: document
                for document in documents
                if document.get("kind") == "HorizontalPodAutoscaler"
            }
            long_running = {
                document["metadata"]["name"]: document
                for document in documents
                if document.get("kind") in {"Deployment", "StatefulSet"}
            }
            self.assertEqual(set(hpa_targets), set(long_running))
            for name, workload in long_running.items():
                self.assertNotIn(
                    "replicas",
                    workload["spec"],
                    f"{name}: HPA must remain the sole SSA owner of scale",
                )

            for monitor_kind, monitor_name in (
                ("ServiceMonitor", "ioarr-oauth2-proxy"),
                ("ServiceMonitor", "ioarr-apisix"),
                ("ServiceMonitor", "ioarr-ioarrdata-api"),
                ("PodMonitor", "ioarr-mqtt-kafka-bridge"),
                ("PodMonitor", "ioarr-ioarrdata-consumers"),
                ("ServiceMonitor", "ioarr-runtime-controller"),
                ("ServiceMonitor", "ioarr-runtime-worker"),
                ("PrometheusRule", "ioarr-production-slo"),
            ):
                monitor = by_kind_name[(monitor_kind, monitor_name)]
                self.assertEqual(
                    monitor["metadata"]["labels"]["monitoring.ioarr.io/enabled"],
                    "true",
                )

            for consumer_name in (
                "ioarrdata-gps-consumer",
                "ioarrdata-sensor-consumer",
            ):
                consumer_hpa = by_kind_name[("HorizontalPodAutoscaler", consumer_name)]
                self.assertEqual(consumer_hpa["spec"]["maxReplicas"], 3)
                self.assertEqual(
                    consumer_hpa["spec"]["scaleTargetRef"],
                    {
                        "apiVersion": "apps/v1",
                        "kind": "Deployment",
                        "name": consumer_name,
                    },
                )
                container = by_kind_name[("Deployment", consumer_name)]["spec"][
                    "template"
                ]["spec"]["containers"][0]
                self.assertIn(
                    {"name": "metrics", "containerPort": 9100},
                    container["ports"],
                )
                self.assertEqual(
                    container["readinessProbe"]["httpGet"],
                    {"path": "/readyz", "port": "metrics"},
                )
                self.assertEqual(
                    container["livenessProbe"]["httpGet"],
                    {"path": "/healthz", "port": "metrics"},
                )

            runtime_worker = by_kind_name[("Deployment", "ioarrhost-runtime-worker")][
                "spec"
            ]["template"]["spec"]["containers"][0]
            self.assertTrue(
                by_kind_name[("Service", "ioarrhost-runtime-worker")]["spec"][
                    "publishNotReadyAddresses"
                ]
            )
            self.assertIn(
                {"name": "metrics", "containerPort": 9102},
                runtime_worker["ports"],
            )
            self.assertEqual(
                runtime_worker["readinessProbe"]["httpGet"],
                {"path": "/health/ready", "port": "metrics"},
            )
            self.assertEqual(
                runtime_worker["livenessProbe"]["httpGet"],
                {"path": "/health/live", "port": "metrics"},
            )
            controller_monitor = by_kind_name[
                ("ServiceMonitor", "ioarr-runtime-controller")
            ]["spec"]["endpoints"][0]
            self.assertEqual(controller_monitor["scheme"], "https")
            self.assertEqual(
                controller_monitor["tlsConfig"]["serverName"],
                "ioarrhost-runtime-controller.ioarr.svc.cluster.local",
            )
            self.assertEqual(
                controller_monitor["tlsConfig"]["ca"]["secret"],
                {
                    "name": runtime_controller_tls_secret_name,
                    "key": "ca.crt",
                },
            )

            expected_monitoring_ports = {
                "monitoring-identity-ingress": {44180},
                "monitoring-ioarrdata-ingress": {9101},
                "monitoring-ingestion-ingress": {8080, 9100},
                "ioarrhost-runtime-worker-ingress": {9102},
            }
            for policy_name, expected_ports in expected_monitoring_ports.items():
                policy = by_kind_name[("NetworkPolicy", policy_name)]
                monitoring_ports = {
                    port["port"]
                    for ingress_rule in policy["spec"]["ingress"]
                    for port in ingress_rule["ports"]
                }
                self.assertEqual(monitoring_ports, expected_ports)
                for ingress_rule in policy["spec"]["ingress"]:
                    for source in ingress_rule["from"]:
                        self.assertEqual(
                            source["podSelector"]["matchLabels"],
                            {"monitoring.ioarr.io/scraper": "true"},
                        )

            ingress_policy = by_kind_name[("NetworkPolicy", "oauth2-proxy-ingress")]
            ingress_peer = ingress_policy["spec"]["ingress"][0]["from"][0]
            self.assertEqual(
                ingress_peer["namespaceSelector"]["matchLabels"],
                {"kubernetes.io/metadata.name": "ingress-nginx"},
            )
            self.assertEqual(
                ingress_peer["podSelector"]["matchLabels"],
                {
                    "app.kubernetes.io/name": "ingress-nginx",
                    "app.kubernetes.io/component": "controller",
                },
            )

            for service_name in (
                "ioarrdata-core",
                "ioarrdata-gps",
                "ioarrdata-sensor",
            ):
                service_port = {
                    "ioarrdata-core": 7000,
                    "ioarrdata-gps": 7001,
                    "ioarrdata-sensor": 7002,
                }[service_name]
                workload = by_kind_name[("Deployment", service_name)]
                application = workload["spec"]["template"]["spec"]["containers"][0]
                application_env = {
                    item["name"]: item for item in application.get("env", [])
                }
                self.assertEqual(
                    application_env["IOARRDATA_OIDC_CLIENT_ID"]["valueFrom"][
                        "secretKeyRef"
                    ]["key"],
                    "ioarrdata-oidc-client-id",
                )
                self.assertEqual(
                    application_env["IOARRDATA_OIDC_CLIENT_SECRET"]["valueFrom"][
                        "secretKeyRef"
                    ]["key"],
                    "ioarrdata-oidc-client-secret",
                )
                metrics_proxy = next(
                    container
                    for container in workload["spec"]["template"]["spec"]["containers"]
                    if container["name"] == "metrics-proxy"
                )
                self.assertEqual(
                    metrics_proxy["command"],
                    ["python", "-m", "ioarrdata_common.metrics_proxy"],
                )
                self.assertEqual(
                    metrics_proxy["args"][:6],
                    [
                        "--upstream",
                        f"http://127.0.0.1:{service_port}/metrics/",
                        "--upstream-ready",
                        f"http://127.0.0.1:{service_port}/health/ready/",
                        "--upstream-host",
                        service_name,
                    ],
                )
                service = by_kind_name[("Service", service_name)]
                self.assertIn(
                    {"name": "metrics", "port": 9101, "targetPort": "metrics"},
                    service["spec"]["ports"],
                )

            prometheus_rule = by_kind_name[("PrometheusRule", "ioarr-production-slo")]
            alerts = [
                rule
                for group in prometheus_rule["spec"]["groups"]
                for rule in group["rules"]
                if "alert" in rule
            ]
            self.assertTrue(alerts)
            self.assertIn(
                "IoARRConsumerNoAssignedCapacity",
                {alert["alert"] for alert in alerts},
            )
            self.assertTrue(
                {
                    "IoARRRuntimeControllerUnavailable",
                    "IoARRRuntimeKubernetesBackendUnavailable",
                    "IoARRRuntimeWorkerUnavailable",
                    "IoARRRuntimeOperationBacklogOld",
                    "IoARRRuntimeOperationBacklogHigh",
                    "IoARRRuntimeOperationStuck",
                }.issubset({alert["alert"] for alert in alerts})
            )
            for alert in alerts:
                self.assertIn("severity", alert["labels"])
                self.assertIn("owner", alert["labels"])
                self.assertIn("slo", alert["labels"])
                self.assertIn("runbook_url", alert["annotations"])
                self.assertTrue(
                    "service" in alert["labels"] or "by (service)" in alert["expr"],
                    alert["alert"],
                )

    def test_strict_mode_rejects_example_values(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            result = self.render(Path(temporary_directory) / "rendered")
        self.assertEqual(result.returncode, 2)
        self.assertIn("example", result.stderr.lower())

    def test_apisix_dynamic_route_policy_is_fail_closed_and_parseable(self) -> None:
        invalid_policies = (
            (
                {
                    "APISIX_ROUTE_ALLOWED_UPSTREAM_HOSTS": "",
                    "APISIX_ROUTE_ALLOWED_UPSTREAM_SUFFIXES": "",
                },
                "non-empty upstream host or suffix allowlist",
            ),
            (
                {"APISIX_ROUTE_ALLOWED_UPSTREAM_HOSTS": "127.0.0.1"},
                "strict DNS hostnames",
            ),
            (
                {"APISIX_ROUTE_ALLOWED_UPSTREAM_PORTS": ""},
                "non-empty port allowlist",
            ),
            (
                {"APISIX_ROUTE_ALLOWED_UPSTREAM_PORTS": "7000,not-a-port"},
                "only numeric ports",
            ),
            (
                {"APISIX_ROUTE_ALLOWED_UPSTREAM_PORTS": "07000"},
                "canonical ports",
            ),
            (
                {"APISIX_ROUTE_ALLOWED_UPSTREAMS": ""},
                "non-empty exact host:port allowlist",
            ),
            (
                {"APISIX_ROUTE_ALLOWED_UPSTREAMS": "ioarrhost:08000"},
                "canonical DNS host:port pairs",
            ),
            (
                {"APISIX_ROUTE_ALLOWED_UPSTREAMS": "ioarrhost:8000"},
                "exactly match the deployed non-interface bootstrap upstreams",
            ),
        )
        for index, (updates, expected) in enumerate(invalid_policies):
            with (
                self.subTest(updates=updates),
                tempfile.TemporaryDirectory() as directory,
            ):
                result = self.render_with_runtime_config(
                    Path(directory) / f"case-{index}",
                    updates,
                )
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertIn(expected, result.stderr)

        with tempfile.TemporaryDirectory() as directory:
            result = self.render_with_runtime_config(
                Path(directory) / "suffix-only",
                {
                    "APISIX_ROUTE_ALLOWED_UPSTREAM_HOSTS": "",
                    "APISIX_ROUTE_ALLOWED_UPSTREAM_SUFFIXES": (
                        ".ioarr.svc.cluster.local"
                    ),
                },
            )
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("Every APISIX exact upstream", result.stderr)

        with tempfile.TemporaryDirectory() as directory:
            result = self.render_with_runtime_config(
                Path(directory) / "runtime-upstream-allowlist",
                {
                    "APISIX_ROUTE_ALLOWED_UPSTREAM_HOSTS": (
                        "ioarrhost,ioarriot,ioarrdata-core,ioarrdata-gps,"
                        "ioarrdata-sensor,"
                        "ioarrrt-test.ioarr-runtime-apps.svc.cluster.local"
                    ),
                },
            )
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("must not include the runtime-apps namespace", result.stderr)

        def add_runtime_route(documents) -> None:
            config = next(
                document
                for document in documents
                if document.get("metadata", {}).get("name") == "apisix-bootstrap"
            )
            routes = json.loads(config["data"]["routes.json"])
            routes["routes"].append(
                {
                    "id": "ioarr-runtime-test",
                    "uris": ["/runtime-test", "/runtime-test/*"],
                    "plugins": {
                        "proxy-rewrite": {
                            "host": "ioarrrt-test",
                            "headers": {
                                "set": {"X-Forwarded-Proto": "$http_x_forwarded_proto"},
                                "remove": [
                                    "Authorization",
                                    "X-Forwarded-Access-Token",
                                ],
                            },
                        }
                    },
                    "upstream": {
                        "nodes": {
                            "ioarrrt-test.ioarr-runtime-apps.svc.cluster.local:80": 1
                        }
                    },
                }
            )
            config["data"]["routes.json"] = json.dumps(routes)

        with tempfile.TemporaryDirectory() as directory:
            result = self.render_with_kubernetes_mutation(
                Path(directory) / "runtime-route",
                "base/configuration.yaml",
                add_runtime_route,
            )
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("runtime routes are forbidden", result.stderr)

        def retarget_interface_to_runtime(documents) -> None:
            config = next(
                document
                for document in documents
                if document.get("metadata", {}).get("name") == "apisix-bootstrap"
            )
            routes = json.loads(config["data"]["routes.json"])
            interface = next(
                route for route in routes["routes"] if route["id"] == "ioarr-interface"
            )
            interface["upstream"]["nodes"] = {
                "ioarrrt-test.ioarr-runtime-apps.svc.cluster.local:80": 1
            }
            config["data"]["routes.json"] = json.dumps(routes)

        with tempfile.TemporaryDirectory() as directory:
            result = self.render_with_kubernetes_mutation(
                Path(directory) / "runtime-route-target",
                "base/configuration.yaml",
                retarget_interface_to_runtime,
            )
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("runtime upstreams are forbidden", result.stderr)

    def test_apisix_oidc_header_boundary_and_network_policy_are_render_gates(
        self,
    ) -> None:
        def stop_forwarding_ioarrdata_token(documents) -> None:
            config = next(
                document
                for document in documents
                if document.get("metadata", {}).get("name") == "apisix-bootstrap"
            )
            routes = json.loads(config["data"]["routes.json"])
            core_route = next(
                route
                for route in routes["routes"]
                if route["id"] == "ioarr-ioarrdata-core"
            )
            headers = core_route["plugins"]["proxy-rewrite"]["headers"]
            headers["set"].pop("Authorization")
            headers["remove"] = ["Authorization", "X-Forwarded-Access-Token"]
            config["data"]["routes.json"] = json.dumps(routes)

        with tempfile.TemporaryDirectory() as directory:
            result = self.render_with_kubernetes_mutation(
                Path(directory) / "token-leak",
                "base/configuration.yaml",
                stop_forwarding_ioarrdata_token,
            )
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("must exchange the forwarded", result.stderr)

        def remove_ioarrdata_oidc_egress(documents) -> None:
            policy = next(
                document
                for document in documents
                if document.get("metadata", {}).get("name") == "ioarrdata-api-egress"
            )
            policy["spec"]["egress"] = [
                rule
                for rule in policy["spec"]["egress"]
                if all(port["port"] != 443 for port in rule.get("ports", []))
            ]

        with tempfile.TemporaryDirectory() as directory:
            result = self.render_with_kubernetes_mutation(
                Path(directory) / "ioarrdata-oidc-egress",
                "base/network-policies.yaml",
                remove_ioarrdata_oidc_egress,
            )
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("ioarrdata-api-egress", result.stderr)

        def remove_ioarrhost_egress(documents) -> None:
            policy = next(
                document
                for document in documents
                if document.get("metadata", {}).get("name") == "apisix-egress"
            )
            ioarrhost_rule = next(
                rule
                for rule in policy["spec"]["egress"]
                if rule.get("to", [{}])[0]
                .get("podSelector", {})
                .get("matchLabels", {})
                .get("app.kubernetes.io/name")
                == "ioarrhost"
            )
            ioarrhost_rule["ports"][0]["port"] = 8001

        with tempfile.TemporaryDirectory() as directory:
            result = self.render_with_kubernetes_mutation(
                Path(directory) / "network-drift",
                "base/network-policies.yaml",
                remove_ioarrhost_egress,
            )
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("apisix-egress NetworkPolicy", result.stderr)

        def allow_apisix_to_runtime_apps(documents) -> None:
            policy = next(
                document
                for document in documents
                if document.get("metadata", {}).get("name") == "apisix-egress"
            )
            policy["spec"]["egress"].append(
                {
                    "to": [
                        {
                            "namespaceSelector": {
                                "matchLabels": {
                                    "kubernetes.io/metadata.name": (
                                        "ioarr-runtime-apps"
                                    )
                                }
                            },
                            "podSelector": {
                                "matchLabels": {
                                    "app.kubernetes.io/name": "ioarrrt-test"
                                }
                            },
                        }
                    ],
                    "ports": [{"protocol": "TCP", "port": 80}],
                }
            )

        with tempfile.TemporaryDirectory() as directory:
            result = self.render_with_kubernetes_mutation(
                Path(directory) / "apisix-runtime-egress",
                "base/network-policies.yaml",
                allow_apisix_to_runtime_apps,
            )
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("must contain exactly the reviewed core pod peers", result.stderr)

        def add_empty_apisix_peer(documents) -> None:
            policy = next(
                document
                for document in documents
                if document.get("metadata", {}).get("name") == "apisix-egress"
            )
            policy["spec"]["egress"].append(
                {
                    "to": [{}],
                    "ports": [{"protocol": "TCP", "port": 80}],
                }
            )

        with tempfile.TemporaryDirectory() as directory:
            result = self.render_with_kubernetes_mutation(
                Path(directory) / "apisix-empty-peer",
                "base/network-policies.yaml",
                add_empty_apisix_peer,
            )
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("must contain exactly the reviewed core pod peers", result.stderr)

        def overlap_apisix_ipblock_with_pods(documents) -> None:
            policy = next(
                document
                for document in documents
                if document.get("metadata", {}).get("name") == "apisix-egress"
            )
            etcd_rule = next(
                rule
                for rule in policy["spec"]["egress"]
                if rule.get("ports") == [{"protocol": "TCP", "port": 2379}]
            )
            etcd_rule["to"] = [{"ipBlock": {"cidr": "${POD_CIDR}"}}]

        with tempfile.TemporaryDirectory() as directory:
            result = self.render_with_kubernetes_mutation(
                Path(directory) / "apisix-pod-cidr",
                "base/network-policies.yaml",
                overlap_apisix_ipblock_with_pods,
            )
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("must contain exactly the reviewed core pod peers", result.stderr)

        for policy_name, port in (
            ("ioarrhost-runtime-controller-clients-egress", 8081),
            ("ioarrhost-runtime-worker-egress", 5432),
            ("ioarrhost-runtime-controller-egress", 443),
        ):
            with (
                self.subTest(runtime_egress_policy=policy_name),
                tempfile.TemporaryDirectory() as directory,
            ):

                def add_empty_runtime_egress_peer(
                    documents,
                    policy_name=policy_name,
                    port=port,
                ) -> None:
                    policy = next(
                        document
                        for document in documents
                        if document.get("metadata", {}).get("name") == policy_name
                    )
                    policy["spec"]["egress"].append(
                        {
                            "to": [{}],
                            "ports": [{"protocol": "TCP", "port": port}],
                        }
                    )

                result = self.render_with_kubernetes_mutation(
                    Path(directory) / policy_name,
                    "base/network-policies.yaml",
                    add_empty_runtime_egress_peer,
                )
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertIn(policy_name, result.stderr)
            self.assertIn("additional or broad peers are forbidden", result.stderr)

        def add_empty_runtime_controller_ingress_peer(documents) -> None:
            policy = next(
                document
                for document in documents
                if document.get("metadata", {}).get("name")
                == "ioarrhost-runtime-controller-ingress"
            )
            policy["spec"]["ingress"].append(
                {
                    "from": [{}],
                    "ports": [{"protocol": "TCP", "port": 8081}],
                }
            )

        with tempfile.TemporaryDirectory() as directory:
            result = self.render_with_kubernetes_mutation(
                Path(directory) / "runtime-controller-empty-peer",
                "base/network-policies.yaml",
                add_empty_runtime_controller_ingress_peer,
            )
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn(
            "must contain exactly the runtime worker and monitoring scraper peers",
            result.stderr,
        )

        def add_empty_runtime_worker_ingress_peer(documents) -> None:
            policy = next(
                document
                for document in documents
                if document.get("metadata", {}).get("name")
                == "ioarrhost-runtime-worker-ingress"
            )
            policy["spec"]["ingress"].append(
                {
                    "from": [{}],
                    "ports": [{"protocol": "TCP", "port": 9102}],
                }
            )

        with tempfile.TemporaryDirectory() as directory:
            result = self.render_with_kubernetes_mutation(
                Path(directory) / "runtime-worker-empty-peer",
                "base/network-policies.yaml",
                add_empty_runtime_worker_ingress_peer,
            )
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn(
            "must contain exactly the monitoring scraper peer",
            result.stderr,
        )

        def broaden_shared_dns_policy(documents) -> None:
            policy = next(
                document
                for document in documents
                if document.get("metadata", {}).get("name") == "allow-dns-egress"
            )
            policy["spec"]["egress"][0]["to"] = [{}]

        with tempfile.TemporaryDirectory() as directory:
            result = self.render_with_kubernetes_mutation(
                Path(directory) / "shared-dns-empty-peer",
                "base/network-policies.yaml",
                broaden_shared_dns_policy,
            )
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("exact reviewed cluster-wide isolation", result.stderr)

        for workload_name, direction, port in (
            ("apisix", "Egress", 443),
            ("ioarrhost-runtime-controller", "Ingress", 8081),
            ("ioarrhost-runtime-controller", "Egress", 443),
            ("ioarrhost-runtime-worker", "Ingress", 9102),
            ("ioarrhost-runtime-worker", "Egress", 443),
        ):
            with (
                self.subTest(
                    additive_policy_workload=workload_name,
                    additive_policy_direction=direction,
                ),
                tempfile.TemporaryDirectory() as directory,
            ):

                def add_unreviewed_sensitive_policy(
                    documents,
                    workload_name=workload_name,
                    direction=direction,
                    port=port,
                ) -> None:
                    peer_key = "from" if direction == "Ingress" else "to"
                    rule_key = direction.casefold()
                    documents.append(
                        {
                            "apiVersion": "networking.k8s.io/v1",
                            "kind": "NetworkPolicy",
                            "metadata": {
                                "name": (f"unreviewed-{workload_name}-{rule_key}")
                            },
                            "spec": {
                                "podSelector": {
                                    "matchLabels": {
                                        "app.kubernetes.io/name": workload_name
                                    }
                                },
                                "policyTypes": [direction],
                                rule_key: [
                                    {
                                        peer_key: [{}],
                                        "ports": [{"protocol": "TCP", "port": port}],
                                    }
                                ],
                            },
                        }
                    )

                result = self.render_with_kubernetes_mutation(
                    Path(directory) / f"additive-{workload_name}-{direction}",
                    "base/network-policies.yaml",
                    add_unreviewed_sensitive_policy,
                )
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertIn("Unreviewed NetworkPolicy", result.stderr)
            self.assertIn("additive policies are forbidden", result.stderr)

        def add_sensitive_policy_with_misleading_namespace(documents) -> None:
            documents.append(
                {
                    "apiVersion": "networking.k8s.io/v1",
                    "kind": "NetworkPolicy",
                    "metadata": {
                        "name": "unreviewed-worker-egress-other-namespace",
                        "namespace": "unrelated-before-kustomize",
                    },
                    "spec": {
                        "podSelector": {
                            "matchLabels": {
                                "app.kubernetes.io/name": "ioarrhost-runtime-worker"
                            }
                        },
                        "policyTypes": ["Egress"],
                        "egress": [
                            {
                                "to": [{}],
                                "ports": [{"protocol": "TCP", "port": 443}],
                            }
                        ],
                    },
                }
            )

        with tempfile.TemporaryDirectory() as directory:
            result = self.render_with_kubernetes_mutation(
                Path(directory) / "additive-policy-misleading-namespace",
                "base/network-policies.yaml",
                add_sensitive_policy_with_misleading_namespace,
            )
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("Unreviewed NetworkPolicy", result.stderr)
        self.assertIn("additive policies are forbidden", result.stderr)

        def add_component_selected_worker_policy(documents) -> None:
            documents.append(
                {
                    "apiVersion": "networking.k8s.io/v1",
                    "kind": "NetworkPolicy",
                    "metadata": {"name": "unreviewed-worker-component-egress"},
                    "spec": {
                        "podSelector": {
                            "matchLabels": {"app.kubernetes.io/component": "worker"}
                        },
                        "policyTypes": ["Egress"],
                        "egress": [
                            {
                                "to": [{}],
                                "ports": [{"protocol": "TCP", "port": 443}],
                            }
                        ],
                    },
                }
            )

        with tempfile.TemporaryDirectory() as directory:
            result = self.render_with_kubernetes_mutation(
                Path(directory) / "additive-worker-component-policy",
                "base/network-policies.yaml",
                add_component_selected_worker_policy,
            )
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("Unreviewed NetworkPolicy", result.stderr)
        self.assertIn("additive policies are forbidden", result.stderr)

    def test_dependency_ports_must_match_network_policies(self) -> None:
        invalid_values = {
            "KAFKA_BOOTSTRAP_SERVERS": (
                (
                    "kafka-0.example.invalid:9092,kafka-1.example.invalid:9093,"
                    "kafka-2.example.invalid:9093"
                ),
                "TCP port 9093",
            ),
            "ETCD_ENDPOINT_1": (
                "https://etcd-0.example.invalid:2380",
                "TCP port 2379",
            ),
            "OIDC_INTROSPECTION_URL": (
                "https://identity.example.invalid:8443/oauth2/introspect",
                "TCP port 443",
            ),
            "OTEL_COLLECTOR_HTTP_ENDPOINT": (
                "https://otel.example.invalid:4318/v1/traces",
                "TCP port 443",
            ),
        }
        for key, (value, expected) in invalid_values.items():
            with self.subTest(key=key):
                self.assert_value_rejected(key, value, expected)

    def test_endpoint_values_reject_yaml_escape_characters(self) -> None:
        invalid_values = {
            "double quote": (
                "OIDC_ISSUER_URL",
                'https://identity.example.invalid/realms/ioarr"',
            ),
            "single quote": (
                "OIDC_INTROSPECTION_URL",
                "https://identity.example.invalid/oauth2/introspect'",
            ),
            "backslash": (
                "OTEL_COLLECTOR_HTTP_ENDPOINT",
                "https://otel.example.invalid/v1\\traces",
            ),
            "newline": (
                "ETCD_ENDPOINT_1",
                "https://etcd-0.example.invalid:2379\nignored",
            ),
            "space": (
                "OIDC_ISSUER_URL",
                "https://identity.example.invalid/realms/io arr",
            ),
            "non-ASCII": (
                "OIDC_ISSUER_URL",
                "https://identity.example.invalid/realms/archidéal",
            ),
        }
        for case, (key, value) in invalid_values.items():
            with self.subTest(case=case):
                self.assert_value_rejected(
                    key,
                    value,
                    "visible ASCII without whitespace, control characters, "
                    "quotes or backslashes",
                )

    def test_endpoint_values_reject_multi_document_yaml_injection(self) -> None:
        self.assert_value_rejected(
            "OIDC_ISSUER_URL",
            (
                'https://identity.example.invalid/realms/ioarr"\n'
                "---\napiVersion: v1\nkind: Secret\nmetadata:\n"
                "  name: injected\n#"
            ),
            "quotes or backslashes",
        )

    def test_https_endpoints_require_canonical_dns_host_path_and_port(self) -> None:
        invalid_values = {
            "OIDC_ISSUER_URL": (
                "https://127.0.0.1/realms/ioarr",
                "DNS hostname",
            ),
            "OIDC_INTROSPECTION_URL": (
                "https://identity.example.invalid:0443/oauth2/introspect",
                "canonical DNS hostname and numeric port",
            ),
            "OTEL_COLLECTOR_HTTP_ENDPOINT": (
                "https://otel.example.invalid/v1/%traces",
                "invalid URL path",
            ),
            "ETCD_ENDPOINT_1": (
                "https://etcd-0.example.invalid:2379/v3",
                "must not contain a path",
            ),
        }
        for key, (value, expected) in invalid_values.items():
            with self.subTest(key=key):
                self.assert_value_rejected(key, value, expected)

    def test_network_trust_boundaries_are_disjoint_and_private(self) -> None:
        invalid_values = {
            "KAFKA_EGRESS_CIDR": (
                "198.51.100.0/24",
                "IPv4 RFC1918",
            ),
            "POD_CIDR": (
                "198.51.100.0/24",
                "IPv4 RFC1918",
            ),
            "INGRESS_PROXY_CIDR": (
                "198.51.100.0/24",
                "IPv4 RFC1918",
            ),
            "INGRESS_NAMESPACE": (
                "ioarr",
                "distinct trust boundaries",
            ),
            "MONITORING_NAMESPACE": (
                "ingress-nginx",
                "distinct trust boundaries",
            ),
            "MQTT_EGRESS_CIDR": (
                "10.100.0.0/24",
                "KAFKA_EGRESS_CIDR must not overlap MQTT_EGRESS_CIDR",
            ),
            "OIDC_EGRESS_CIDR": (
                "128.0.0.0/1",
                "no broader than /20",
            ),
            "GITHUB_EGRESS_CIDR": (
                "8000::/1",
                "no broader than /48",
            ),
        }
        for key, (value, expected) in invalid_values.items():
            with self.subTest(key=key):
                self.assert_value_rejected(key, value, expected)

        def add_service(service_type: str):
            def mutate(documents) -> None:
                documents.append(
                    {
                        "apiVersion": "v1",
                        "kind": "Service",
                        "metadata": {"name": "runtime-exposure-test"},
                        "spec": {
                            "type": service_type,
                            "selector": {"app": "runtime-test"},
                            "ports": [{"port": 80, "targetPort": 8080}],
                        },
                    }
                )

            return mutate

        for service_type in ("NodePort", "LoadBalancer", "ExternalName"):
            with (
                self.subTest(runtime_service_type=service_type),
                tempfile.TemporaryDirectory() as directory,
            ):
                result = self.render_with_kubernetes_mutation(
                    Path(directory) / service_type.casefold(),
                    "runtime-apps/serviceaccount.yaml",
                    add_service(service_type),
                )
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertIn("must declare type ClusterIP", result.stderr)

        def add_cluster_ip_with_external_address(documents) -> None:
            documents.append(
                {
                    "apiVersion": "v1",
                    "kind": "Service",
                    "metadata": {"name": "runtime-external-ip-test"},
                    "spec": {
                        "type": "ClusterIP",
                        "externalIPs": ["192.0.2.10"],
                        "selector": {"app": "runtime-test"},
                        "ports": [{"port": 80, "targetPort": 8080}],
                    },
                }
            )

        with tempfile.TemporaryDirectory() as directory:
            result = self.render_with_kubernetes_mutation(
                Path(directory) / "cluster-ip-with-external-address",
                "runtime-apps/serviceaccount.yaml",
                add_cluster_ip_with_external_address,
            )
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("must not declare any external or node port", result.stderr)

        def add_exposure_kind(kind: str):
            def mutate(documents) -> None:
                documents.append(
                    {
                        "apiVersion": {
                            "Ingress": "networking.k8s.io/v1",
                            "Gateway": "gateway.networking.k8s.io/v1",
                            "Route": "route.openshift.io/v1",
                        }[kind],
                        "kind": kind,
                        "metadata": {"name": "runtime-exposure-test"},
                        "spec": {},
                    }
                )

            return mutate

        for kind in ("Ingress", "Gateway", "Route"):
            with (
                self.subTest(runtime_exposure_kind=kind),
                tempfile.TemporaryDirectory() as directory,
            ):
                result = self.render_with_kubernetes_mutation(
                    Path(directory) / kind.casefold(),
                    "runtime-apps/serviceaccount.yaml",
                    add_exposure_kind(kind),
                )
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertIn(f"must not contain {kind}", result.stderr)

        def add_unreviewed_runtime_crd(documents) -> None:
            documents.append(
                {
                    "apiVersion": "networking.istio.io/v1",
                    "kind": "VirtualService",
                    "metadata": {
                        "name": "runtime-exposure-via-unreviewed-crd",
                        "namespace": "ioarr-runtime-apps",
                    },
                    "spec": {"hosts": ["runtime.example.invalid"]},
                }
            )

        with tempfile.TemporaryDirectory() as directory:
            result = self.render_with_kubernetes_mutation(
                Path(directory) / "runtime-unreviewed-crd",
                "runtime-apps/serviceaccount.yaml",
                add_unreviewed_runtime_crd,
            )
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("exactly the reviewed static resource inventory", result.stderr)

        def add_explicitly_runtime_scoped_ingress(documents) -> None:
            documents.append(
                {
                    "apiVersion": "networking.k8s.io/v1",
                    "kind": "Ingress",
                    "metadata": {
                        "name": "runtime-exposure-outside-tree",
                        "namespace": "ioarr-runtime-apps",
                    },
                    "spec": {},
                }
            )

        with tempfile.TemporaryDirectory() as directory:
            result = self.render_with_kubernetes_mutation(
                Path(directory) / "runtime-ingress-outside-tree",
                "base/services.yaml",
                add_explicitly_runtime_scoped_ingress,
            )
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("must not contain Ingress", result.stderr)

        def add_explicitly_runtime_scoped_configmap(documents) -> None:
            documents.append(
                {
                    "apiVersion": "v1",
                    "kind": "ConfigMap",
                    "metadata": {
                        "name": "runtime-config-outside-tree",
                        "namespace": "ioarr-runtime-apps",
                    },
                    "data": {"unexpected": "true"},
                }
            )

        with tempfile.TemporaryDirectory() as directory:
            result = self.render_with_kubernetes_mutation(
                Path(directory) / "runtime-config-outside-tree",
                "base/services.yaml",
                add_explicitly_runtime_scoped_configmap,
            )
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("must live only in the reviewed runtime-apps tree", result.stderr)

        def redirect_platform_kustomization_to_runtime_apps(documents) -> None:
            kustomization = next(
                document
                for document in documents
                if document.get("kind") == "Kustomization"
            )
            kustomization["namespace"] = "ioarr-runtime-apps"

        with tempfile.TemporaryDirectory() as directory:
            result = self.render_with_kubernetes_mutation(
                Path(directory) / "platform-kustomization-runtime-namespace",
                "base/kustomization.yaml",
                redirect_platform_kustomization_to_runtime_apps,
            )
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("namespace transforms in other kustomizations", result.stderr)

        def import_runtime_tree_from_production_overlay(documents) -> None:
            kustomization = next(
                document
                for document in documents
                if document.get("kind") == "Kustomization"
            )
            kustomization["resources"].append("../../runtime-apps")

        with tempfile.TemporaryDirectory() as directory:
            result = self.render_with_kubernetes_mutation(
                Path(directory) / "production-imports-runtime-tree",
                "overlays/production/kustomization.yaml",
                import_runtime_tree_from_production_overlay,
            )
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("cross-tree runtime-apps resources", result.stderr)

        def add_unreviewed_runtime_namespace_label(documents) -> None:
            namespace = next(
                document
                for document in documents
                if document.get("kind") == "Namespace"
            )
            namespace["metadata"]["labels"]["runtime.ioarr.io/unreviewed"] = "true"

        with tempfile.TemporaryDirectory() as directory:
            result = self.render_with_kubernetes_mutation(
                Path(directory) / "runtime-namespace-extra-label",
                "runtime-apps/namespace.yaml",
                add_unreviewed_runtime_namespace_label,
            )
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("exactly its reviewed production Namespace", result.stderr)

        def import_additional_runtime_resource(documents) -> None:
            kustomization = next(
                document
                for document in documents
                if document.get("kind") == "Kustomization"
            )
            kustomization["resources"].append("../base/services.yaml")

        with tempfile.TemporaryDirectory() as directory:
            result = self.render_with_kubernetes_mutation(
                Path(directory) / "runtime-kustomization-import",
                "runtime-apps/kustomization.yaml",
                import_additional_runtime_resource,
            )
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("exactly the reviewed local baseline resources", result.stderr)

        for forbidden_field, forbidden_value in (
            (
                "patches",
                [{"path": "unreviewed-runtime-patch.yaml"}],
            ),
            (
                "configMapGenerator",
                [{"name": "unreviewed-runtime-config", "literals": ["key=value"]}],
            ),
        ):
            with (
                self.subTest(runtime_kustomization_field=forbidden_field),
                tempfile.TemporaryDirectory() as directory,
            ):

                def add_forbidden_runtime_kustomization_field(
                    documents,
                    forbidden_field=forbidden_field,
                    forbidden_value=forbidden_value,
                ) -> None:
                    kustomization = next(
                        document
                        for document in documents
                        if document.get("kind") == "Kustomization"
                    )
                    kustomization[forbidden_field] = forbidden_value

                result = self.render_with_kubernetes_mutation(
                    Path(directory) / f"runtime-{forbidden_field}",
                    "runtime-apps/kustomization.yaml",
                    add_forbidden_runtime_kustomization_field,
                )
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertIn(
                "exactly the reviewed local baseline resources",
                result.stderr,
            )

        def add_runtime_network_policy(documents) -> None:
            documents.append(
                {
                    "apiVersion": "networking.k8s.io/v1",
                    "kind": "NetworkPolicy",
                    "metadata": {
                        "name": "runtime-apps-allow-ingress",
                        "namespace": "ioarr-runtime-apps",
                    },
                    "spec": {
                        "podSelector": {},
                        "policyTypes": ["Ingress"],
                        "ingress": [{}],
                    },
                }
            )

        with tempfile.TemporaryDirectory() as directory:
            result = self.render_with_kubernetes_mutation(
                Path(directory) / "extra-runtime-policy",
                "runtime-apps/network-policies.yaml",
                add_runtime_network_policy,
            )
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("additional policies are forbidden", result.stderr)

    def test_admin_group_must_be_distinct_from_edge_admission(self) -> None:
        self.assert_value_rejected(
            "OIDC_ADMIN_GROUP",
            "ioarr-production-readers",
            "must be distinct from OIDC_ALLOWED_GROUP",
        )

    def test_release_id_keeps_every_job_name_within_kubernetes_limits(self) -> None:
        self.assert_value_rejected(
            "RELEASE_ID",
            "a" * 40,
            "at most 39 characters",
        )
        self.assert_value_rejected(
            "RELEASE_ID",
            "none",
            "reserved promotion-state sentinel",
        )

    def test_force_refuses_to_replace_an_unmarked_directory(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            output = Path(temporary_directory) / "owned-by-someone-else"
            output.mkdir()
            (output / "important.txt").write_text("preserve me\n", encoding="utf-8")
            result = self.render(output, "--allow-example", "--force")
            self.assertEqual(result.returncode, 2)
            self.assertIn("unmarked output", result.stderr)
            self.assertEqual(
                (output / "important.txt").read_text(encoding="utf-8"),
                "preserve me\n",
            )

    def test_ordered_deployer_is_executable_and_sequences_promotion(self) -> None:
        deployer = ROOT / "deploy/kubernetes/deploy-production.sh"
        self.assertTrue(os.access(deployer, os.X_OK))
        bash = bash_executable()
        self.assertIsNotNone(
            bash, "A Bash interpreter is required for shell syntax checks."
        )
        result = subprocess.run(
            [bash, "-n", str(deployer)],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

        script = deployer.read_text(encoding="utf-8")
        phases = [
            'apply_file "$rendered/overlays/production/external-secrets.yaml"',
            'apply_file "$rendered/base/private-network-preflight.yaml"',
            'apply_file "$rendered/base/network-policies.yaml"',
            'apply_file "$rendered/base/preflight.yaml"',
            'apply_file "$rendered/base/jobs.yaml"',
            'apply_file "$rendered/base/observability.yaml"',
            'for controller_name in "${controller_order[@]}"; do',
            'apply_file "$rendered/base/bootstrap.yaml"',
            'apply_file "$rendered/overlays/production/ingress.yaml"',
        ]
        offsets = [script.index(phase) for phase in phases]
        self.assertEqual(offsets, sorted(offsets))
        verification = script.index('python "$script_dir/verify-release.py"')
        rendering = script.index('python "$script_dir/render.py"')
        invocation_preparation = script.index(
            'python "$script_dir/prepare-invocation-jobs.py"'
        )
        bundle_rendering = script.index(
            'kubectl kustomize "$rendered/overlays/production"'
        )
        first_kubectl = script.index('known_context="$(kubectl config get-contexts')
        self.assertLess(verification, rendering)
        self.assertLess(rendering, invocation_preparation)
        self.assertLess(invocation_preparation, bundle_rendering)
        self.assertLess(verification, first_kubectl)
        crd_preflight = script.index("required_crds=(")
        reference_preflight = script.index("require_cluster_condition()")
        ingress_preflight = script.index(
            'python "$script_dir/validate-ingress-controller.py"'
        )
        first_mutation = script.index(
            'apply_cluster_file "$rendered/base/namespace.yaml"'
        )
        self.assertLess(crd_preflight, first_mutation)
        self.assertLess(reference_preflight, first_mutation)
        self.assertLess(ingress_preflight, first_mutation)
        self.assertIn(
            "--field-manager=ioarr-production --dry-run=server",
            " ".join(script.replace("\\\n", " ").split()),
        )
        for crd in (
            "externalsecrets.external-secrets.io",
            "clustersecretstores.external-secrets.io",
            "certificates.cert-manager.io",
            "clusterissuers.cert-manager.io",
            "servicemonitors.monitoring.coreos.com",
            "podmonitors.monitoring.coreos.com",
            "prometheusrules.monitoring.coreos.com",
        ):
            self.assertIn(crd, script)
        for value_key in (
            "INGRESS_CLASS",
            "INGRESS_NAMESPACE",
            "INGRESS_PROXY_CIDR",
            "CLUSTER_ISSUER",
            "SECRET_STORE_NAME",
            "MONITORING_NAMESPACE",
            "VALKEY_HOST",
        ):
            self.assertIn(f"read_value {value_key}", script)
        for cluster_reference in (
            '"namespace/$ingress_namespace"',
            '"namespace/$monitoring_namespace"',
            '"ingressclass.networking.k8s.io/$ingress_class"',
            '"clusterissuer.cert-manager.io/$cluster_issuer" Ready',
            '"clustersecretstore.external-secrets.io/$secret_store_name" Ready',
            '"apiservice.apiregistration.k8s.io/v1beta1.metrics.k8s.io" Available',
        ):
            self.assertIn(cluster_reference, script.replace("\\\n", " "))
        self.assertIn('"k8s.io/ingress-nginx"', script)
        self.assertIn(
            "app.kubernetes.io/name=ingress-nginx,"
            "app.kubernetes.io/component=controller",
            script,
        )
        self.assertIn("socket.getaddrinfo", script)
        for argument in (
            "--release-manifest",
            "--release-bundle",
            "--release-evidence-dir",
        ):
            self.assertIn(argument, script)
        self.assertIn(
            'runtime_secret_name="ioarr-runtime-secrets-$release_id"',
            script,
        )
        runtime_secret_ready = script.index(
            'wait_created_once_external_secret "$runtime_secret_name"'
        )
        self.assertNotIn(
            'force_and_wait_periodic_external_secret "$runtime_secret_name"',
            script,
        )
        self.assertIn(
            'patch "secret/$name" --type=merge --patch \'{"immutable":true}\'',
            " ".join(script.replace("\\\n", " ").split()),
        )
        self.assertIn("jsonpath='{.immutable}'", script)
        valkey_tls_gate = script.index("validate-valkey-url.py", runtime_secret_ready)
        private_dns_gate = script.index(
            'apply_file "$rendered/base/private-network-preflight.yaml"',
            valkey_tls_gate,
        )
        network_policy_mutation = script.index(
            'apply_file "$rendered/base/network-policies.yaml"'
        )
        migration_phase = script.index('apply_file "$rendered/base/jobs.yaml"')
        self.assertLess(runtime_secret_ready, valkey_tls_gate)
        self.assertLess(valkey_tls_gate, private_dns_gate)
        self.assertLess(private_dns_gate, network_policy_mutation)
        self.assertLess(valkey_tls_gate, migration_phase)
        self.assertIn("go-template='{{ index .data \"valkey-url\" }}'", script)
        ingest_token_extract = script.index(
            "ioarrdata-ingest-token",
            runtime_secret_ready,
        )
        production_smoke = script.index("--exercise-api-ingest")
        self.assertLess(runtime_secret_ready, ingest_token_extract)
        self.assertLess(ingest_token_extract, production_smoke)
        self.assertIn('(umask 077; : > "$ingest_token_file")', script)
        self.assertIn(
            'IOARR_INGEST_TOKEN_FILE="$ingest_token_file"',
            script,
        )
        self.assertNotIn("--health-only", script)
        self.assertNotIn('IOARR_INGEST_TOKEN_FILE="$(', script)
        self.assertIn(
            'apply_file "$rendered/overlays/production/synthetic-smoke.yaml"',
            script,
        )
        self.assertIn('"job/$apisix_bootstrap_job"', script)
        self.assertIn('"job/$private_network_preflight_job"', script)
        self.assertIn('"job/$kafka_preflight_job"', script)
        self.assertIn('"job/$production_smoke_job"', script)
        self.assertNotIn('"job/kafka-preflight-$release_id"', script)
        self.assertNotIn('"job/production-smoke-$release_id"', script)
        self.assertIn('--kafka "$rendered/base/preflight.yaml"', script)
        self.assertIn(
            '--private-network "$rendered/base/private-network-preflight.yaml"',
            script,
        )
        self.assertNotIn('smoke_device_id="ioarr-smoke-$release_id"', script)
        self.assertIn('--device-id "$smoke_device_id"', script)
        self.assertIn(
            '--pods "$success_pods_json" --values "$values_file" '
            '--expected-release "$release_id"',
            " ".join(script.replace("\\\n", " ").split()),
        )
        self.assertNotIn('patch "$controller"', script)
        self.assertIn('apply_file "$controller_manifest"', script)
        self.assertLess(
            script.index('python "$script_dir/prepare-rollouts.py"'),
            script.index('for controller_name in "${controller_order[@]}"; do'),
        )

    def test_operator_production_smoke_runs_fresh_mqtt_and_database_gate(self) -> None:
        smoke = ROOT / "deploy/kubernetes/smoke-production.sh"
        self.assertTrue(os.access(smoke, os.X_OK))
        bash = bash_executable()
        self.assertIsNotNone(
            bash, "A Bash interpreter is required for shell syntax checks."
        )
        result = subprocess.run(
            [bash, "-n", str(smoke)],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

        script = smoke.read_text(encoding="utf-8")
        self.assertIn(
            'runtime_secret_name="ioarr-runtime-secrets-$release_id"',
            script,
        )
        self.assertIn('"secret/$runtime_secret_name"', script)
        self.assertIn('python "$script_dir/prepare-invocation-jobs.py"', script)
        self.assertIn(
            '--synthetic "$rendered/overlays/production/synthetic-smoke.yaml"', script
        )
        self.assertIn('"job/$production_smoke_job"', script)
        self.assertIn('controllers_json="$work_dir/controllers.json"', script)
        self.assertIn('pods_json="$work_dir/pods.json"', script)
        self.assertIn('ingress_json="$work_dir/ingress.json"', script)
        self.assertIn('python "$script_dir/validate-release-coherence.py"', script)
        self.assertIn('--expected-release "$release_id"', script)
        self.assertIn('--values "$values_file"', script)
        self.assertIn('--ingress "$ingress_json"', script)
        self.assertIn("Refusing to reuse an existing production smoke Job", script)
        self.assertIn('python "$script_dir/validate-production-smoke-job.py"', script)
        self.assertIn("--exercise-api-ingest", script)
        self.assertIn('--device-id "$smoke_device_id"', script)
        makefile = (ROOT / "Makefile").read_text(encoding="utf-8")
        production_smoke = makefile.split("production-smoke:", 1)[1]
        self.assertIn("deploy/kubernetes/smoke-production.sh", production_smoke)
        self.assertNotIn("python scripts/check-architecture.py", production_smoke)


if __name__ == "__main__":
    unittest.main()
