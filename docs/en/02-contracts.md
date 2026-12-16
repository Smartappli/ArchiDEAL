# Identity, validation and storage

[IoARR](README.md) · [Français](../fr/02-contracts.md) · **English** · [Deutsch](../de/02-contracts.md) · [Nederlands](../nl/02-contracts.md) · [Español](../es/02-contracts.md) · [Português](../pt/02-contracts.md)

B17 reports 21.5 °C twice. Did the sensor take two readings, or did the same message arrive twice? Compare the identifiers in the table before you count the rows.

## Identifiers and correlation

| Field | Example or topic | Use |
| --- | --- | --- |
| `device_id` | `b17` | Identify the station in the MQTT topic |
| `message_id` | `b17-t-72` | Keep the value for retransmission |
| `event_id` | `raw.sensor` | Track the normalised event produced by the bridge |
| `source_event_id` | `features.events` | Link Flink output to its source |

## From delivery to write

```mermaid
sequenceDiagram
    participant M as MQTT
    participant B as IoARRIoT
    participant K as Kafka
    participant C as IoARRData
    M->>B: PUBLISH QoS 1
    B->>K: raw.gps / raw.sensor
    K-->>B: Kafka acknowledgement
    B-->>M: PUBACK
    K->>C: Normalised event
    C->>C: PostgreSQL transaction
    C-->>K: Offset commit
```

The bridge scopes `message_id` to a device and topic. A disconnect after Kafka acknowledgement can cause redelivery. IoARRData checks `source + event_id` first, then the normalised payload hash. HTTP and Kafka share the write logic.

## Diagnose by layer

- `raw.gps` → `/ioarrdata/gps/api/wildfi/gps/` · `latitude`, `longitude`
- `raw.sensor` → `/ioarrdata/sensor/api/wildfi/sensor/` · `sensor_type`, `value`, `unit`
- `dlq.events` → `errors`, `mqtt_topic`, `device_id`

In the dead-letter queue record missing fields and the schema version. Reproduce the problem with synthetic data. Assign a new source ID to a new measurement. For replay use the original message.

[Publish a location and a temperature](12-events.md) · [Trace a Flink job to storage](14-stream.md)

---

← [Where does a temperature reading go?](01-architecture.md) · [IoARR](README.md) · [Access, routes and isolation](03-access.md) →
