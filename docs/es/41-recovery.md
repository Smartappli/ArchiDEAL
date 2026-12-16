# Copia y recuperación

[ArchiDEAL](README.md) · [Français](../fr/41-recovery.md) · [English](../en/41-recovery.md) · [Deutsch](../de/41-recovery.md) · [Nederlands](../nl/41-recovery.md) · **Español** · [Português](../pt/41-recovery.md)

El RPO limita la pérdida de datos tolerable. El RTO indica el tiempo objetivo de recuperación. Usa UTC. Son objetivos de Kubernetes.

| Servicio | RPO | RTO | Prueba |
| --- | --- | --- | --- |
| PostgreSQL | 5 min | 60 min | Recuperación a un instante, revisiones y bajas verificadas |
| Kafka | 5 min | 2 h | Particiones, permisos y offsets |
| MQTT | 15 min | 60 min | Reconexión y sesión persistente |
| etcd | 1 h | 30 min | Instantánea e inventario de rutas |
| Valkey | 15 min | 30 min | Lectura, escritura y nueva sesión |

## Orden de recuperación aislada

```mermaid
flowchart TD
  A["Pausar escrituras"] --> B["DNS · KMS · OIDC"]
  B --> C[PostgreSQL] --> D[Kafka] --> E[MQTT]
  E --> F["Valkey · etcd"] --> G["Controladores Kubernetes"]
  G --> H["Servicios y rutas"]
  H --> I["Validar y reabrir por fases"]
```

1. Aísla el origen de escrituras para evitar dos sitios activos. Conserva copias, offsets, inventarios y registros antes de los cambios.

2. Restaura en aislamiento. Compara los identificadores guardados con los eventos reenviados. Verifica rutas dinámicas de DEALHost, sesiones y permisos por separado.

3. Antes de reabrir prueba una lectura y una escritura controlada. Documenta pérdida y duración. Practica la recuperación mensual y la regional cada trimestre.

**B · RustFS** — Copia versiones, metadatos y marcadores de borrado fuera del host. Conserva los archivos referenciados por el savepoint de Flink y prueba el reinicio desde la copia aislada.

[Taller · Decidir cuándo reanudar el servicio](22-recovery.md) · [Práctica 6 · Elegir un punto de recuperación](35-release.md)

---

← [Parámetros, versiones y comandos](40-config.md) · [ArchiDEAL](README.md) · [Diagnóstico por síntoma](42-troubleshooting.md) →
