# Réagir aux 25 alertes Kubernetes

[ArchiDEAL](README.md) · **Français** · [English](../en/43-alerts.md) · [Deutsch](../de/43-alerts.md) · [Nederlands](../nl/43-alerts.md) · [Español](../es/43-alerts.md) · [Português](../pt/43-alerts.md)

Chaque nom ci-dessous reprend le suffixe de la règle `ArchiDEAL` dans `deploy/kubernetes/base/observability.yaml`. Avant toute intervention, consignez le groupe de services touché, le début de l’alerte, la dernière version saine et les changements récents.

| Alerte | Première vérification |
| --- | --- |
| `EdgeErrorBudgetFastBurn`, `EdgeErrorBudgetSlowBurn` | Comparer les deux fenêtres et isoler la route en 5xx. |
| `EdgeLatencyHigh` | Séparer latence réseau et durée du service amont. |
| `APISIXUnavailable`, `OAuth2ProxyUnavailable` | Comparer les cibles Prometheus aux pods prêts et tester la connexion. |
| `APISIXEtcdUnavailable` | Vérifier quorum, chaîne TLS et état des routes avant toute publication. |
| `RuntimeControllerUnavailable`, `RuntimeKubernetesBackendUnavailable`, `RuntimeWorkerUnavailable` | Vérifier le contrôleur, ses droits sur l’API Kubernetes et les workers disponibles. |
| `RuntimeOperationBacklogOld`, `RuntimeOperationBacklogHigh`, `RuntimeOperationStuck` | Repérer la plus ancienne opération et comparer état demandé et observé avant de réessayer. |
| `BridgeUnavailable`, `BridgeReplicaDegraded` | Contrôler les réplicas et les dépendances MQTT et Kafka. |
| `BridgeDeliveryErrors`, `BridgeKafkaLatencyHigh` | Comparer confirmations Kafka, ACL et capacité des courtiers. |
| `BridgeDlqRatioHigh`, `ConsumerRejectedRatioHigh` | Échantillonner des rejets anonymisés par schéma et producteur. |
| `GPSConsumerUnavailable`, `SensorConsumerUnavailable`, `ConsumerNoAssignedCapacity` | Comparer les partitions disponibles et celles attribuées au groupe. |
| `ConsumerCommitFailure`, `ConsumerDatabaseErrors` | Distinguer validation de position et transaction SQL. Préserver les positions avant toute reprise. |
| `ConsumerFreshnessHigh`, `ConsumerInvalidEventClock` | Contrôler UTC, dérive, partitions en retard et temps de première insertion. |

Fermez l’incident après un test fonctionnel et le retour des indicateurs à leur plage habituelle. Notez la durée, la perte éventuelle et la personne chargée du suivi.

[Superviser du navigateur à PostgreSQL](04-operations.md) · [Sauvegarde et reprise](41-recovery.md)

---

← [Dépanner par symptôme](42-troubleshooting.md) · [ArchiDEAL](README.md) · [ArchiDEAL](README.md) →
