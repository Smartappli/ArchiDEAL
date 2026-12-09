import json
import unittest
from unittest.mock import patch

import yaml

from scripts import watch_oauth2_proxy as watch


class OAuth2ProxyWatchTests(unittest.TestCase):
    endpoint = "repos/example/archideal/issues"

    def setUp(self):
        self.pin = {
            "source_release": watch.RELEASE + "v7.9.9",
            "image": "quay.io/oauth2-proxy/oauth2-proxy@sha256:" + "a" * 64,
        }

    def release(self, tag):
        return {
            "tag_name": tag,
            "html_url": watch.RELEASE + tag,
            "draft": False,
            "prerelease": False,
        }

    def test_schedule_can_only_read_code_and_maintain_issues(self):
        workflow = watch.PINS.parents[2] / ".github/workflows/watch-oauth2-proxy.yml"
        config = yaml.load(workflow.read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
        self.assertEqual(set(config["on"]), {"schedule", "workflow_dispatch"})
        self.assertEqual(config["permissions"], {"contents": "read", "issues": "write"})
        self.assertEqual(config["jobs"]["review"]["if"], "github.ref == 'refs/heads/main'")

    def test_only_newer_stable_official_versions_trigger_review(self):
        for tag in ("v7.9.9", "v7.8.10"):
            self.assertIsNone(watch.reconcile(self.pin, self.release(tag), [], self.endpoint))
        for release in (
            self.release("v7.10.0-rc.1"),
            self.release("v7.10.0") | {"draft": True},
            self.release("v7.10.0") | {"prerelease": True},
            self.release("v7.10.0") | {"html_url": "https://example.org/release"},
        ):
            with self.subTest(release=release), self.assertRaises(ValueError):
                watch.reconcile(self.pin, release, [], self.endpoint)

    def test_review_is_idempotent_and_reuses_one_ticket(self):
        release = self.release("v7.10.0")
        method, path, fields = watch.reconcile(self.pin, release, [], self.endpoint)
        self.assertEqual((method, path), ("POST", self.endpoint))
        self.assertIn(self.pin["image"], fields["body"])
        ticket = fields | {"number": 17, "state": "open"}
        self.assertIsNone(watch.reconcile(self.pin, release, [ticket], self.endpoint))
        closed = ticket | {"state": "closed"}
        self.assertIsNone(watch.reconcile(self.pin, release, [closed], self.endpoint))
        update = watch.reconcile(self.pin, self.release("v8.0.0"), [closed], self.endpoint)
        self.assertEqual(update[:2], ("PATCH", self.endpoint + "/17"))
        self.assertEqual(update[2]["state"], "open")
        adopted = self.pin | {"source_release": release["html_url"]}
        self.assertEqual(
            watch.reconcile(adopted, release, [ticket], self.endpoint),
            ("PATCH", self.endpoint + "/17", {"state": "closed"}),
        )

    def test_manual_issues_and_pull_requests_are_left_alone(self):
        issues = [{"body": "unrelated"}, {"body": watch.MARKER, "pull_request": {}}]
        self.assertEqual(
            watch.reconcile(self.pin, self.release("v8.0.0"), issues, self.endpoint)[0], "POST"
        )

    def test_main_reads_all_bot_issue_pages_and_sends_a_structured_update(self):
        ticket = {
            "number": 17,
            "title": "Review official OAuth2 Proxy v7.0.0",
            "body": watch.MARKER,
            "state": "closed",
        }
        release = self.release("v7.10.0")
        with (
            patch.dict("os.environ", {"GITHUB_REPOSITORY": "example/archideal"}),
            patch.object(watch, "PINS") as pins,
            patch("builtins.print"),
            patch.object(
                watch.subprocess,
                "check_output",
                side_effect=[json.dumps(release), json.dumps([[], [ticket]])],
            ) as read,
            patch.object(watch.subprocess, "run") as write,
        ):
            pins.read_text.return_value = json.dumps(
                {"images": [self.pin | {"values_key": "IMAGE_OAUTH2_PROXY"}]}
            )
            watch.main()
        self.assertIn("--paginate", read.call_args.args[0])
        self.assertIn("creator=github-actions%5Bbot%5D", read.call_args.args[0][-1])
        command = write.call_args.args[0]
        self.assertIn(self.endpoint + "/17", command)
        self.assertIn("PATCH", command)
        self.assertEqual(json.loads(write.call_args.kwargs["input"])["state"], "open")
