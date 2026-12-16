# Respond to the 25 Kubernetes alerts

[ArchiDEAL](README.md) · [Français](../fr/43-alerts.md) · **English** · [Deutsch](../de/43-alerts.md) · [Nederlands](../nl/43-alerts.md) · [Español](../es/43-alerts.md) · [Português](../pt/43-alerts.md)

Each name below is the suffix of an `ArchiDEAL` rule in `deploy/kubernetes/base/observability.yaml`. Before intervention record the affected service group, alert start time, last healthy release and recent changes.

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

← [Troubleshoot by symptom](42-troubleshooting.md) · [ArchiDEAL](README.md) · [ArchiDEAL](README.md) →
