# Überwachung vom Browser bis PostgreSQL

[IoARR](README.md) · [Français](../fr/04-operations.md) · [English](../en/04-operations.md) · **Deutsch** · [Nederlands](../nl/04-operations.md) · [Español](../es/04-operations.md) · [Português](../pt/04-operations.md)

Die Seite lädt schnell, zeigt für B17 aber noch die Temperatur von gestern. Prüfen Sie zuerst den Zeitpunkt der letzten Messung. In der Tabelle sehen Sie, welches Team Ihnen bei der Suche nach der Verzögerung helfen kann.

## Ziele über 30 Tage

| Kennzahl | Ziel | Zuständigkeit |
| --- | --- | --- |
| APISIX-Verfügbarkeit | 99.9 % | Plattform |
| API-Latenz | p95 < 750 ms | Plattform |
| MQTT → Kafka Zustellung | 99.9 % | Eingang |
| Erste Speicherung | p95 < 60 s | Daten |
| Kafka-Rückstand in Zeit | p95 < 60 s | Daten |
| Ablehnungen | < 0.5 % | Verträge |

Kalibrieren Sie die Ziele im Staging. Trennen Sie Testverkehr. Neustarts setzen Zähler zurück und erneute Zustellungen können ohne neue Messwerte ansteigen.

## Prüfreihenfolge

```mermaid
flowchart TD
  X["Lesefehler"] --> A["Ingress · OIDC · APISIX"]
  Y["Fehlender Messwert"] --> B["MQTT · Kafka"]
  B --> C["Ablehnungen und Uhren"]
  C --> D["Konsument und Datenbank"]
  A --> Z["Abruf prüfen"]
  D --> Z
```

1. `apisix_http_status` · Teilen Sie 5xx durch die Summe aus 2xx, 3xx und 5xx. Schnellalarm bei 7,2 % über 5 Min. und 1 Std., langsamer Verbrauch bei 0,75 % über 1 und 24 Std.

2. `ioarriot_bridge_received_total` / `ioarriot_bridge_forwarded_total` · Vergleichen Sie beide Brückenzähler im selben Zeitraum. Prüfen Sie vor einem Neustart die Broker.

3. `ioarrdata_consumer_event_age_seconds` · Prüfen Sie Quellzeit, Rückstand je Partition und Schreibfehler. Dokumentieren Sie UTC-Zeitraum, Version und erfolgreichen Abruf nach der Korrektur.

[Übung 4 · Fehlerbudget berechnen](33-budget.md) · [Übung 5 · Aktualität messen](34-lag.md) · [Fehlersuche nach Symptom](42-troubleshooting.md)

---

← [Zugriff, Routen und Isolation](03-access.md) · [IoARR](README.md) · [Produktionsfreigabe vorbereiten](05-production.md) →
