from __future__ import annotations

import json
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]


class PlatformIntegrationTests(unittest.TestCase):
    def test_rustfs_proxy_routes_match_the_edge_and_monitoring(self) -> None:
        proxy = (REPO_ROOT / "haproxy" / "rustfs.cfg").read_text(encoding="utf-8")
        caddy = (REPO_ROOT / "caddy" / "Caddyfile").read_text(encoding="utf-8")
        prometheus = (REPO_ROOT / "prometheus" / "prometheus.yml").read_text(encoding="utf-8")
        self.assertIn("reverse_proxy rustfs:9000", caddy)
        self.assertRegex(caddy, r"(?m)^\s*key_type p384\s*$")
        self.assertIn("bind :9000", proxy)
        self.assertIn("rustfs:8405", prometheus)
        self.assertIn("bind :8405", proxy)

    def test_rustfs_dashboard_uses_s3_backend_metrics(self) -> None:
        path = REPO_ROOT / "grafana" / "dashboards" / "50-rustfs-storage.json"
        dashboard = json.loads(path.read_text(encoding="utf-8"))
        queries = [target["expr"] for panel in dashboard["panels"] for target in panel["targets"]]
        for metric in (
            "haproxy_server_status",
            "haproxy_server_bytes_in_total",
            "haproxy_server_bytes_out_total",
        ):
            self.assertTrue(any(metric in query and 'proxy="s3"' in query for query in queries))

    def test_airflow_and_streaming_components_coexist(self) -> None:
        compose_text = (REPO_ROOT / "docker-compose.yml").read_text(encoding="utf-8")
        expected_services = [
            "airflow-scheduler",
            "airflow-worker",
            "kafka1",
            "kafka2",
            "kafka3",
            "flink-jobmanager",
            "flink-taskmanager-1",
            "beam-jobserver",
            "mqtt-kafka-bridge",
            "stream-normalizer",
        ]
        for service in expected_services:
            self.assertIn(f"  {service}:", compose_text, f"Missing integration service: {service}")

    def test_core_event_topics_are_bootstrapped(self) -> None:
        compose_text = (REPO_ROOT / "docker-compose.yml").read_text(encoding="utf-8")
        expected_topics = [
            "raw.sensor",
            "raw.gps",
            "raw.image2d.meta",
            "raw.image3d.meta",
            "raw.video2d.meta",
            "raw.video3d.meta",
            "features.events",
            "state.latest",
            "dlq.events",
            "governance.data.products",
            "governance.access.requests",
            "governance.permission.events",
            "governance.intermediation.log",
            "governance.transfer.notices",
            "governance.research.projects",
            "governance.research.outputs",
            "governance.dataset.catalog",
            "governance.data_management_plans",
            "governance.repository.exports",
            "dataact.product.catalog",
            "dataact.user.access.requests",
            "dataact.third_party.sharing",
            "dataact.user.exports",
            "dataact.safeguards",
            "dataact.legal_basis.checks",
            "security.asset.inventory",
            "security.incident.events",
            "security.vulnerability.findings",
            "security.sbom.attestations",
            "security.patch.events",
            "resilience.backup.tests",
            "resilience.operational.risk",
            "resilience.third_party.risk",
            "compliance.scope.decisions",
            "compliance.control.assessments",
            "compliance.reporting.channels",
            "compliance.legal.dossier",
            "cra.product.lifecycle",
        ]

        for topic in expected_topics:
            self.assertIn(f"--topic {topic}", compose_text, f"Missing topic: {topic}")

    def test_images_that_import_contracts_build_from_repo_root(self) -> None:
        compose_text = (REPO_ROOT / "docker-compose.yml").read_text(encoding="utf-8")

        self.assertIn("dockerfile: orchestration/Dockerfile", compose_text)
        self.assertIn("dockerfile: mqtt-kafka-bridge/Dockerfile", compose_text)
        self.assertIn("dockerfile: stream-normalizer/Dockerfile", compose_text)
        self.assertIn("http://127.0.0.1:8080/healthz", compose_text)
        self.assertIn("./ioarriot_contracts:/opt/airflow/ioarriot_contracts:ro", compose_text)


if __name__ == "__main__":
    unittest.main()
