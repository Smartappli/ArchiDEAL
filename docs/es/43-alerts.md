# Responder a las 25 alertas de Kubernetes

[ArchiDEAL](README.md) · [Français](../fr/43-alerts.md) · [English](../en/43-alerts.md) · [Deutsch](../de/43-alerts.md) · [Nederlands](../nl/43-alerts.md) · **Español** · [Português](../pt/43-alerts.md)

Cada nombre corresponde al sufijo de una regla `ArchiDEAL` en `deploy/kubernetes/base/observability.yaml`. Antes de intervenir registra los servicios afectados, el inicio de la alerta, la última versión sana y los cambios recientes.

| Alerta | Primera comprobación |
| --- | --- |
| `EdgeErrorBudgetFastBurn`, `EdgeErrorBudgetSlowBurn` | Compara ambas ventanas y aísla la ruta con 5xx. |
| `EdgeLatencyHigh` | Separa tiempo de red y servicio. |
| `APISIXUnavailable`, `OAuth2ProxyUnavailable` | Compara objetivos Prometheus con pods listos y prueba el acceso. |
| `APISIXEtcdUnavailable` | Verifica cuórum, cadena TLS y rutas antes de publicar. |
| `RuntimeControllerUnavailable`, `RuntimeKubernetesBackendUnavailable`, `RuntimeWorkerUnavailable` | Revisa controlador, permisos de API y workers disponibles. |
| `RuntimeOperationBacklogOld`, `RuntimeOperationBacklogHigh`, `RuntimeOperationStuck` | Localiza la operación más antigua y compara estado deseado y observado antes de reintentar. |
| `BridgeUnavailable`, `BridgeReplicaDegraded` | Comprueba réplicas, MQTT y Kafka. |
| `BridgeDeliveryErrors`, `BridgeKafkaLatencyHigh` | Compara confirmaciones Kafka, ACL y capacidad de los brókeres. |
| `BridgeDlqRatioHigh`, `ConsumerRejectedRatioHigh` | Muestrea rechazos anonimizados por esquema y productor. |
| `GPSConsumerUnavailable`, `SensorConsumerUnavailable`, `ConsumerNoAssignedCapacity` | Compara particiones disponibles y asignadas al grupo. |
| `ConsumerCommitFailure`, `ConsumerDatabaseErrors` | Distingue confirmación de offset y transacción SQL. Conserva los offsets antes de recuperar. |
| `ConsumerFreshnessHigh`, `ConsumerInvalidEventClock` | Verifica UTC, desfase, retraso por partición y primera inserción. |

Cierra tras una prueba funcional y la normalización de indicadores. Registra duración, pérdidas y responsable del seguimiento.

[Supervisar del navegador a PostgreSQL](04-operations.md) · [Copia y recuperación](41-recovery.md)

---

← [Diagnóstico por síntoma](42-troubleshooting.md) · [ArchiDEAL](README.md) · [ArchiDEAL](README.md) →
