# Identiteit, validatie en opslag

[IoARR](README.md) · [Français](../fr/02-contracts.md) · [English](../en/02-contracts.md) · [Deutsch](../de/02-contracts.md) · **Nederlands** · [Español](../es/02-contracts.md) · [Português](../pt/02-contracts.md)

B17 meldt tweemaal 21,5 °C. Heeft de sensor twee metingen gedaan of is hetzelfde bericht twee keer aangekomen? Vergelijk de identificatiecodes in de tabel voordat u de rijen telt.

## Identificatie en koppeling

| Veld | Voorbeeld of topic | Gebruik |
| --- | --- | --- |
| `device_id` | `b17` | Station in het MQTT-topic herkennen |
| `message_id` | `b17-t-72` | Bij herverzending behouden |
| `event_id` | `raw.sensor` | Genormaliseerde gebeurtenis van de brug volgen |
| `source_event_id` | `features.events` | Flink-uitvoer aan de bron koppelen |

## Van aflevering tot opslag

```mermaid
sequenceDiagram
    participant M as MQTT
    participant B as IoARRIoT
    participant K as Kafka
    participant C as IoARRData
    M->>B: PUBLISH QoS 1
    B->>K: raw.gps / raw.sensor
    K-->>B: Kafka-bevestiging
    B-->>M: PUBACK
    K->>C: Genormaliseerde gebeurtenis
    C->>C: PostgreSQL-transactie
    C-->>K: Offset vastleggen
```

De brug koppelt `message_id` aan een apparaat en topic. Uitval na de Kafka-bevestiging kan herlevering veroorzaken. IoARRData controleert eerst `source + event_id` en daarna de hash van de genormaliseerde inhoud. HTTP en Kafka delen de schrijflogica.

## Diagnose per laag

- `raw.gps` → `/ioarrdata/gps/api/wildfi/gps/` · `latitude`, `longitude`
- `raw.sensor` → `/ioarrdata/sensor/api/wildfi/sensor/` · `sensor_type`, `value`, `unit`
- `dlq.events` → `errors`, `mqtt_topic`, `device_id`

Noteer bij afgewezen berichten de ontbrekende velden en schemaversie. Reproduceer de fout met testgegevens. Geef een nieuwe meting een nieuwe bron-ID. Hergebruik het oorspronkelijke bericht bij herhaling.

[Een positie en een temperatuur publiceren](12-events.md) · [Volg een Flink-taak tot de opslag](14-stream.md)

---

← [Welke weg legt een temperatuurmeting af?](01-architecture.md) · [IoARR](README.md) · [Toegang, routes en isolatie](03-access.md) →
