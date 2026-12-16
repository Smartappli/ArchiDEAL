# Reageren op de 25 Kubernetes-meldingen

[IoARR](README.md) · [Français](../fr/43-alerts.md) · [English](../en/43-alerts.md) · [Deutsch](../de/43-alerts.md) · **Nederlands** · [Español](../es/43-alerts.md) · [Português](../pt/43-alerts.md)

Zoek de melding in de tabel op zonder het voorvoegsel `IoARR`. De volledige regel staat in `deploy/kubernetes/base/observability.yaml`. Noteer vooraf welke diensten getroffen zijn, wanneer de melding begon, welke versie nog werkte en wat er sindsdien veranderd is.

| Melding | Eerste controle |
| --- | --- |
| `EdgeErrorBudgetFastBurn`, `EdgeErrorBudgetSlowBurn` | Vergelijk beide vensters en zoek de route met 5xx. |
| `EdgeLatencyHigh` | Splits netwerk- en dienstlatentie. |
| `APISIXUnavailable`, `OAuth2ProxyUnavailable` | Vergelijk Prometheus-doelen met gereedstaande pods en test aanmelden. |
| `APISIXEtcdUnavailable` | Controleer quorum, TLS-keten en routes vóór publicatie. |
| `RuntimeControllerUnavailable`, `RuntimeKubernetesBackendUnavailable`, `RuntimeWorkerUnavailable` | Controleer controller, Kubernetes-API-rechten en beschikbare workers. |
| `RuntimeOperationBacklogOld`, `RuntimeOperationBacklogHigh`, `RuntimeOperationStuck` | Zoek de oudste bewerking en vergelijk gewenste en actuele toestand vóór herhaling. |
| `BridgeUnavailable`, `BridgeReplicaDegraded` | Controleer replica’s, MQTT en Kafka. |
| `BridgeDeliveryErrors`, `BridgeKafkaLatencyHigh` | Vergelijk Kafka-bevestigingen, ACL’s en brokercapaciteit. |
| `BridgeDlqRatioHigh`, `ConsumerRejectedRatioHigh` | Controleer geanonimiseerde afwijzingen per schema en producent. |
| `GPSConsumerUnavailable`, `SensorConsumerUnavailable`, `ConsumerNoAssignedCapacity` | Vergelijk beschikbare partities en groepstoewijzingen. |
| `ConsumerCommitFailure`, `ConsumerDatabaseErrors` | Onderscheid offset-commit en SQL-transactie. Bewaar offsets vóór herstel. |
| `ConsumerFreshnessHigh`, `ConsumerInvalidEventClock` | Controleer UTC, klokafwijking, achterstand en eerste opslag. |

Sluit na een functionele controle en normalisatie van de indicatoren. Noteer duur, mogelijk verlies en verantwoordelijke voor opvolging.

[Bewaking van browser tot PostgreSQL](04-operations.md) · [Back-up en herstel](41-recovery.md)

---

← [Problemen per symptoom oplossen](42-troubleshooting.md) · [IoARR](README.md) →
