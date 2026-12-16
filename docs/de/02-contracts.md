# Identität, Prüfung und Speicherung

[IoARR](README.md) · [Français](../fr/02-contracts.md) · [English](../en/02-contracts.md) · **Deutsch** · [Nederlands](../nl/02-contracts.md) · [Español](../es/02-contracts.md) · [Português](../pt/02-contracts.md)

B17 meldet zweimal 21,5 °C. Hat der Sensor zweimal gemessen oder ist dieselbe Nachricht zweimal angekommen? Vergleichen Sie die Kennungen in der Tabelle, bevor Sie die Zeilen zählen.

## Kennungen und Zuordnung

| Feld | Beispiel oder Topic | Zweck |
| --- | --- | --- |
| `device_id` | `b17` | Station im MQTT-Topic bestimmen |
| `message_id` | `b17-t-72` | Bei Wiederholung beibehalten |
| `event_id` | `raw.sensor` | Normalisiertes Ereignis der Brücke verfolgen |
| `source_event_id` | `features.events` | Flink-Ausgabe der Quelle zuordnen |

## Von Zustellung bis Speicherung

```mermaid
sequenceDiagram
    participant M as MQTT
    participant B as IoARRIoT
    participant K as Kafka
    participant C as IoARRData
    M->>B: PUBLISH QoS 1
    B->>K: raw.gps / raw.sensor
    K-->>B: Kafka-Bestätigung
    B-->>M: PUBACK
    K->>C: Normalisiertes Ereignis
    C->>C: PostgreSQL-Transaktion
    C-->>K: Offset bestätigen
```

Die Brücke ordnet `message_id` einem Gerät und Topic zu. Nach der Kafka-Bestätigung kann ein Verbindungsabbruch eine erneute Zustellung auslösen. IoARRData prüft zuerst `source + event_id`, dann den Hash der normalisierten Nutzdaten. HTTP und Kafka nutzen dieselbe Schreiblogik.

## Diagnose nach Schicht

- `raw.gps` → `/ioarrdata/gps/api/wildfi/gps/` · `latitude`, `longitude`
- `raw.sensor` → `/ioarrdata/sensor/api/wildfi/sensor/` · `sensor_type`, `value`, `unit`
- `dlq.events` → `errors`, `mqtt_topic`, `device_id`

Notieren Sie bei abgewiesenen Ereignissen fehlende Felder und die Schemaversion. Reproduzieren Sie den Fehler mit Testdaten. Neue Messungen erhalten eine neue Quellkennung. Bei Wiederholung verwenden Sie die Originalnachricht.

[Position und Temperatur senden](12-events.md) · [Einen Flink-Job bis zum Speicher verfolgen](14-stream.md)

---

← [Welchen Weg nimmt ein Temperaturmesswert?](01-architecture.md) · [IoARR](README.md) · [Zugriff, Routen und Isolation](03-access.md) →
