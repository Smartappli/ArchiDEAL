# Respond to the 25 Kubernetes alerts

[IoARR](README.md) · [Français](../fr/43-alerts.md) · **English** · [Deutsch](../de/43-alerts.md) · [Nederlands](../nl/43-alerts.md) · [Español](../es/43-alerts.md) · [Português](../pt/43-alerts.md)

Find your alert in the table by dropping the `IoARR` prefix from its name. You can check the full rule in `deploy/kubernetes/base/observability.yaml`. Before making changes, record which services are affected, when the alert began, the last working release and what has changed since.

| Alert | First check |
| --- | --- |
| `EdgeErrorBudgetFastBurn`, `EdgeErrorBudgetSlowBurn` | Compare both windows and isolate the route returning 5xx. |
| `EdgeLatencyHigh` | Separate network and upstream service time. |
| `APISIXUnavailable`, `OAuth2ProxyUnavailable` | Compare Prometheus targets with ready pods and test sign-in. |
| `APISIXEtcdUnavailable` | Check quorum, TLS chain and route state before publication. |
| `RuntimeControllerUnavailable`, `RuntimeKubernetesBackendUnavailable`, `RuntimeWorkerUnavailable` | Check the controller, Kubernetes API permissions and available workers. |
| `RuntimeOperationBacklogOld`, `RuntimeOperationBacklogHigh`, `RuntimeOperationStuck` | Find the oldest operation and compare desired and observed state before retrying. |
| `BridgeUnavailable`, `BridgeReplicaDegraded` | Check replica count and MQTT and Kafka dependencies. |
| `BridgeDeliveryErrors`, `BridgeKafkaLatencyHigh` | Compare Kafka acknowledgements, ACLs and broker capacity. |
| `BridgeDlqRatioHigh`, `ConsumerRejectedRatioHigh` | Sample redacted rejections by schema and producer. |
| `GPSConsumerUnavailable`, `SensorConsumerUnavailable`, `ConsumerNoAssignedCapacity` | Compare available partitions with group assignments. |
| `ConsumerCommitFailure`, `ConsumerDatabaseErrors` | Distinguish offset commits from SQL transactions. Preserve offsets before recovery. |
| `ConsumerFreshnessHigh`, `ConsumerInvalidEventClock` | Check UTC, drift, lagging partitions and first insert time. |

Close after a functional check and a return to normal indicators. Record duration, potential loss and follow-up owner.

[Monitor from browser to PostgreSQL](04-operations.md) · [Backup and recovery](41-recovery.md)

---

← [Troubleshoot by symptom](42-troubleshooting.md) · [IoARR](README.md) →
