# Übung 5 · Aktualität messen

[ArchiDEAL](README.md) · [Français](../fr/34-lag.md) · [English](../en/34-lag.md) · **Deutsch** · [Nederlands](../nl/34-lag.md) · [Español](../es/34-lag.md) · [Português](../pt/34-lag.md)

[Interaktives Labor](../index.html#de/34-lag)

Die Uhren sind auf UTC synchronisiert. Die Messungen stammen vom selben Tag.

## 1. Versuch

Berechnen Sie das Alter in Sekunden beim ersten Einfügen.

```mermaid
sequenceDiagram
    participant S as Station
    participant K as Kafka
    participant D as DEALData
    S->>K: Messzeit
    K->>D: raw.sensor
    D->>D: Erste Speicherung
```

| Fall | Messung / Einfügen |
| --- | --- |
| A | `10:00:02 / 10:00:17` |
| B | `10:00:50 / 10:02:05` |
| C | `10:01:13 / 10:02:13` |

Öffnen Sie Übung 5 im Offline-Labor. Sagen Sie jedes Ergebnis voraus und notieren Sie die verwendete Regel.

## 2. Musterlösung

**A → 15 · B → 75 · C → 60**

B überschreitet eine Minutengrenze. C dauert genau 60 Sekunden. Das p95-Ziel liegt unter 60 Sekunden. Drei Werte belegen kein 30-Tage-Ergebnis.

## 3. Vertiefung

Prüfen Sie bei negativen Werten zuerst Zeitstempel und Uhrabweichung.

[Überwachung vom Browser bis PostgreSQL](04-operations.md)

---

← [Übung 4 · Fehlerbudget berechnen](33-budget.md) · [ArchiDEAL](README.md) · [Übung 6 · Wiederherstellungspunkt wählen](35-release.md) →
