from pathlib import Path
import re
import runpy
import tempfile
import tomllib
import unittest

import yaml


ROOT = Path(__file__).resolve().parents[1]
PINNED_IMAGE = re.compile(r"^[^\s@]+@sha256:[0-9a-f]{64}$")
PRODUCTION_DOCKERFILES = (
    "deploy/apisix/Dockerfile",
    "deploy/apisix-runtime/Dockerfile",
    "components/DEALIoT/management-console/Dockerfile",
    "components/DEALIoT/mqtt-kafka-bridge/Dockerfile",
    "components/DEALHost/Dockerfile",
    "components/DEALData/core_layer/Dockerfile",
    "components/DEALData/gps_layer/Dockerfile",
    "components/DEALData/sensor_layer/Dockerfile",
    "components/DEALInterface/Dockerfile",
)


class ProductionImageContracts(unittest.TestCase):
    def test_apisix_build_rejects_a_base_outside_the_reviewed_digest(self) -> None:
        policy_root = ROOT / "deploy/kubernetes"
        image = yaml.safe_load(
            (policy_root / "supply-chain-policy.yaml").read_text(encoding="utf-8")
        )["images"]["IMAGE_APISIX"]
        validate_base = runpy.run_path(str(policy_root / "apisix_base.py"))["validate_base"]
        self.assertEqual(image["repository"], "ghcr.io/smartappli/archideal-apisix")
        with tempfile.TemporaryDirectory() as directory:
            checkout = Path(directory)
            dockerfile = checkout / image["dockerfile"]
            dockerfile.parent.mkdir(parents=True)
            source = (ROOT / image["dockerfile"]).read_text(encoding="utf-8")
            digest = image["upstreamBase"]["reference"].split("@")[1]
            for case, recipe in (
                ("different digest", source.replace(digest, f"sha256:{'a' * 64}")),
                ("extra stage", source + "\nFROM busybox:latest\n"),
            ):
                with self.subTest(case=case):
                    dockerfile.write_text(recipe, encoding="utf-8")
                    with self.assertRaises(ValueError):
                        validate_base(image, checkout)

    def test_every_production_base_image_is_pinned_by_digest(self) -> None:
        for relative_path in PRODUCTION_DOCKERFILES:
            with self.subTest(dockerfile=relative_path):
                dockerfile = ROOT / relative_path
                base_images = [
                    line.split()[1]
                    for line in dockerfile.read_text(encoding="utf-8").splitlines()
                    if line.strip().upper().startswith("FROM ")
                ]
                self.assertTrue(base_images)
                for image in base_images:
                    if image == "scratch":
                        continue
                    self.assertRegex(image, PINNED_IMAGE)

    def test_dealhost_installs_only_hash_locked_runtime_dependencies(self) -> None:
        dockerfile = (ROOT / "components/DEALHost/Dockerfile").read_text(
            encoding="utf-8"
        )
        lock = (ROOT / "components/DEALHost/requirements.lock").read_text(
            encoding="utf-8"
        )

        self.assertIn("--require-hashes", dockerfile)
        self.assertIn("--only-binary :all:", dockerfile)
        self.assertNotIn("pip install --no-cache-dir .", dockerfile)
        self.assertIn("--hash=sha256:", lock)
        self.assertIn("uv export --frozen", lock.splitlines()[1])

    def test_mqtt_bridge_runtime_avoids_unneeded_os_packages(self) -> None:
        manifest = tomllib.loads(
            (ROOT / "components/DEALIoT/mqtt-kafka-bridge/Cargo.toml").read_text(
                encoding="utf-8"
            )
        )
        rdkafka = manifest["dependencies"]["rdkafka"]

        self.assertFalse(rdkafka["default-features"])
        self.assertEqual(
            set(rdkafka["features"]),
            {"cmake-build", "libz-static", "ssl-vendored", "tokio"},
        )
        smoke_script = (ROOT / "scripts/smoke-architecture.sh").read_text(
            encoding="utf-8"
        )
        self.assertIn("mqtt-kafka-bridge --healthcheck", smoke_script)
        self.assertNotRegex(smoke_script, r"mqtt-kafka-bridge\s+\\?\s*wget\b")

    def test_production_build_contexts_exclude_common_secret_files(self) -> None:
        contexts = (
            "deploy/apisix/.dockerignore",
            "components/DEALIoT/.dockerignore",
            "components/DEALHost/.dockerignore",
            "components/DEALData/.dockerignore",
            "components/DEALInterface/.dockerignore",
        )
        for relative_path in contexts:
            with self.subTest(context=relative_path):
                ignore = (ROOT / relative_path).read_text(encoding="utf-8")
                self.assertRegex(ignore, r"(?m)^\*\*/\.env$|^\.env\*?$|^\.env\.\*$")
                self.assertRegex(ignore, r"(?m)^\*\*/\*\.key$|^\*\.key$")

        apisix_context = (ROOT / "deploy/apisix-runtime/.dockerignore").read_text(
            encoding="utf-8"
        )
        self.assertEqual(
            [line.strip() for line in apisix_context.splitlines()
             if line.strip() and not line.lstrip().startswith("#")],
            ["*", "!Dockerfile", "!entrypoint.sh"],
        )

    def test_security_scans_pin_the_reviewed_trivy_engine(self) -> None:
        trivy_steps = []
        for relative_path in (
            ".github/workflows/architecture-smoke.yml",
            ".github/workflows/release-images.yml",
            ".github/workflows/security.yml",
        ):
            workflow = yaml.safe_load((ROOT / relative_path).read_text(encoding="utf-8"))
            for job in workflow["jobs"].values():
                for step in job.get("steps", []):
                    if str(step.get("uses", "")).startswith("aquasecurity/trivy-action@"):
                        trivy_steps.append((relative_path, step))

        self.assertEqual(len(trivy_steps), 8)
        for relative_path, step in trivy_steps:
            with self.subTest(workflow=relative_path, step=step.get("name")):
                self.assertEqual(step.get("with", {}).get("version"), "v0.77.0")

    def test_smoke_scans_the_apisix_runtime_including_unfixed_findings(self) -> None:
        workflow = yaml.safe_load(
            (ROOT / ".github/workflows/architecture-smoke.yml").read_text(encoding="utf-8")
        )
        scans = [
            step["with"] for step in workflow["jobs"]["smoke"]["steps"]
            if step.get("uses", "").startswith("aquasecurity/trivy-action@")
            and "apisix" in step.get("with", {}).get("image-ref", "")
        ]
        self.assertEqual(len(scans), 1)
        self.assertEqual(scans[0]["severity"], "HIGH,CRITICAL")
        self.assertEqual(scans[0]["exit-code"], "1")
        self.assertIs(scans[0]["ignore-unfixed"], False)
        self.assertEqual(set(scans[0]["vuln-type"].split(",")), {"os", "library"})

    def test_release_jobs_check_out_the_report_script_before_enforcing_policy(self) -> None:
        workflow = yaml.safe_load(
            (ROOT / ".github/workflows/release-images.yml").read_text(encoding="utf-8")
        )
        script = "scripts/release-image-reports.sh"
        self.assertTrue((ROOT / script).is_file())
        for job in ("build-scan-sign", "verify-upstream"):
            with self.subTest(job=job):
                steps = workflow["jobs"][job]["steps"]
                gates = [i for i, step in enumerate(steps) if script in step.get("run", "")]
                self.assertEqual(len(gates), 1)
                self.assertTrue(any(
                    re.fullmatch(r"actions/checkout@[0-9a-f]{40}", step.get("uses", ""))
                    for step in steps[:gates[0]]
                ), f"{job} invokes {script} before checkout")

    def test_architecture_smoke_covers_bridge_workspace_and_health_console(self) -> None:
        workflow = yaml.safe_load(
            (ROOT / ".github/workflows/architecture-smoke.yml").read_text(
                encoding="utf-8"
            )
        )
        required_paths = {
            "components/DEALIoT/.dockerignore",
            "components/DEALIoT/Cargo.lock",
            "components/DEALIoT/Cargo.toml",
            "components/DEALIoT/management-console/**",
            "components/DEALIoT/mqtt-kafka-bridge/**",
        }
        events = workflow.get("on", workflow.get(True))
        self.assertIsInstance(events, dict)
        for event_name in ("push", "pull_request"):
            with self.subTest(event=event_name):
                configured_paths = set(events[event_name]["paths"])
                self.assertTrue(required_paths.issubset(configured_paths))

    def test_apisix_tool_image_contains_every_runtime_helper(self) -> None:
        dockerfile = (ROOT / "deploy/apisix/Dockerfile").read_text(encoding="utf-8")
        for helper in (
            "bootstrap.py",
            "health.py",
            "private_network_preflight.py",
        ):
            self.assertIn(helper, dockerfile)


if __name__ == "__main__":
    unittest.main()
