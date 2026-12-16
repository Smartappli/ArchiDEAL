from unittest.mock import patch

from django.core.management import call_command
from django.test import SimpleTestCase, TestCase

from apps.hosting.management.commands import process_runtime_operations as worker
from apps.hosting.models import RuntimeOperation


class OneShotWorkerTests(TestCase):
    def test_once_returns_on_an_empty_queue_without_opening_a_listener(self):
        with patch.object(worker, "RuntimeWorkerMonitor") as monitor:
            call_command("process_runtime_operations", "--once")
        self.assertFalse(RuntimeOperation.objects.exists())
        monitor.assert_not_called()


class WorkerCommandTests(SimpleTestCase):
    def test_polling_worker_reports_heartbeats_and_closes_monitor_on_failure(self):
        with (
            patch.object(worker, "RuntimeOperationProcessor", autospec=True) as processor,
            patch.object(worker, "RuntimeWorkerMonitor", autospec=True) as monitor,
        ):
            processor.return_value.run.side_effect = RuntimeError("queue unavailable")
            with self.assertRaisesMessage(RuntimeError, "queue unavailable"):
                call_command(
                    "process_runtime_operations",
                    "--worker-id", "host-a",
                    "--metrics-bind", "127.0.0.2",
                    "--metrics-port", "9200",
                    "--poll-seconds", "1",
                    "--heartbeat-timeout-seconds", "8",
                )
            processor.assert_called_once_with(worker_id="host-a")
            health = monitor.call_args.kwargs["health"]
            monitor.assert_called_once_with(bind="127.0.0.2", port=9200, health=health)
            monitor.return_value.start.assert_called_once_with()
            processor.return_value.run.assert_called_once_with(
                once=False, poll_seconds=1, heartbeat=health.beat,
            )
            monitor.return_value.stop.assert_called_once_with()

    def test_invalid_options_are_rejected_before_claiming_work(self):
        cases = [
            ("--poll-seconds", "0", "between 0.1 and 60"),
            ("--metrics-bind", "localhost", "IPv4 address literal"),
            ("--metrics-bind", "::1", "IPv4 address literal"),
            ("--metrics-port", "65536", "between 1 and 65535"),
            ("--heartbeat-timeout-seconds", "2", "greater than --poll-seconds"),
        ]
        with patch.object(worker, "RuntimeOperationProcessor") as processor:
            for flag, value, message in cases:
                with self.subTest(flag=flag, value=value):
                    with self.assertRaisesMessage(ValueError, message):
                        call_command("process_runtime_operations", flag, value)
            processor.assert_not_called()
