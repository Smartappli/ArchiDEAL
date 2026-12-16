# Identidad, validación y persistencia

[ArchiDEAL](README.md) · [Français](../fr/02-contracts.md) · [English](../en/02-contracts.md) · [Deutsch](../de/02-contracts.md) · [Nederlands](../nl/02-contracts.md) · **Español** · [Português](../pt/02-contracts.md)

## Identificadores y correlación

| Campo | Ejemplo o tema | Uso |
| --- | --- | --- |
| `device_id` | `b17` | Identificar la estación en el tema MQTT |
| `message_id` | `b17-t-72` | Mantener al retransmitir |
| `event_id` | `raw.sensor` | Seguir el evento normalizado por el puente |
| `source_event_id` | `features.events` | Vincular la salida de Flink con su origen |

## De la entrega a la escritura

```mermaid
sequenceDiagram
    participant M as MQTT
    participant B as DEALIoT
    participant K as Kafka
    participant C as DEALData
    M->>B: PUBLISH QoS 1
    B->>K: raw.gps / raw.sensor
    K-->>B: Confirmación de Kafka
    B-->>M: PUBACK
    K->>C: Evento normalizado
    C->>C: Transacción PostgreSQL
    C-->>K: Confirmación del offset
```

El puente delimita `message_id` por dispositivo y tema. Una desconexión después de la confirmación de Kafka puede provocar otra entrega. DEALData comprueba primero `source + event_id` y después el hash del contenido normalizado. HTTP y Kafka comparten la lógica de escritura.

## Diagnóstico por capa

- `raw.gps` → `/dealdata/gps/api/wildfi/gps/` · `latitude`, `longitude`
- `raw.sensor` → `/dealdata/sensor/api/wildfi/sensor/` · `sensor_type`, `value`, `unit`
- `dlq.events` → `errors`, `mqtt_topic`, `device_id`

En la cola de rechazos anota los campos ausentes y la versión del esquema. Reproduce el fallo con datos ficticios. Asigna un nuevo identificador a cada medición nueva. Al reenviar usa el mensaje original.

[Publicar una posición y una temperatura](12-events.md) · [Seguir un trabajo de Flink hasta el almacenamiento](14-stream.md)

---

← [¿Qué recorrido sigue una lectura de temperatura?](01-architecture.md) · [ArchiDEAL](README.md) · [Acceso, rutas y aislamiento](03-access.md) →
