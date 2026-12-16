# Auf die 25 Kubernetes-Alarme reagieren

[ArchiDEAL](README.md) · [Français](../fr/43-alerts.md) · [English](../en/43-alerts.md) · **Deutsch** · [Nederlands](../nl/43-alerts.md) · [Español](../es/43-alerts.md) · [Português](../pt/43-alerts.md)

Die Namen sind Endungen der Regeln mit Präfix `ArchiDEAL` in `deploy/kubernetes/base/observability.yaml`. Erfassen Sie vor Eingriffen betroffene Dienste, Alarmbeginn, letzte funktionierende Version und jüngste Änderungen.

| Alarm | Erste Prüfung |
| --- | --- |
| `EdgeErrorBudgetFastBurn`, `EdgeErrorBudgetSlowBurn` | Beide Zeitfenster vergleichen und die Route mit 5xx bestimmen. |
| `EdgeLatencyHigh` | Netzwerk- und Dienstlatenz trennen. |
| `APISIXUnavailable`, `OAuth2ProxyUnavailable` | Prometheus-Ziele mit bereiten Pods vergleichen und Anmeldung testen. |
| `APISIXEtcdUnavailable` | Quorum, TLS-Kette und Routen vor Veröffentlichung prüfen. |
| `RuntimeControllerUnavailable`, `RuntimeKubernetesBackendUnavailable`, `RuntimeWorkerUnavailable` | Controller, Kubernetes-API-Rechte und verfügbare Worker prüfen. |
| `RuntimeOperationBacklogOld`, `RuntimeOperationBacklogHigh`, `RuntimeOperationStuck` | Älteste Operation finden und Soll- und Istzustand vor Wiederholung vergleichen. |
| `BridgeUnavailable`, `BridgeReplicaDegraded` | Replikate sowie MQTT und Kafka prüfen. |
| `BridgeDeliveryErrors`, `BridgeKafkaLatencyHigh` | Kafka-Bestätigungen, ACLs und Brokerkapazität abgleichen. |
| `BridgeDlqRatioHigh`, `ConsumerRejectedRatioHigh` | Bereinigte Ablehnungen nach Schema und Produzent prüfen. |
| `GPSConsumerUnavailable`, `SensorConsumerUnavailable`, `ConsumerNoAssignedCapacity` | Verfügbare und zugewiesene Partitionen vergleichen. |
| `ConsumerCommitFailure`, `ConsumerDatabaseErrors` | Offset-Commit und SQL-Transaktion trennen. Offsets vor Wiederanlauf sichern. |
| `ConsumerFreshnessHigh`, `ConsumerInvalidEventClock` | UTC, Uhrabweichung, Partitionsrückstand und erste Speicherung prüfen. |

Schließen Sie nach Funktionstest und Normalisierung der Kennzahlen. Erfassen Sie Dauer, möglichen Verlust und Zuständigkeit für Nacharbeiten.

[Überwachung vom Browser bis PostgreSQL](04-operations.md) · [Sicherung und Wiederherstellung](41-recovery.md)

---

← [Fehlersuche nach Symptom](42-troubleshooting.md) · [ArchiDEAL](README.md) · [ArchiDEAL](README.md) →
