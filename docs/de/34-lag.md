# Übung 5 · Aktualität messen

[IoARR](README.md) · [Français](../fr/34-lag.md) · [English](../en/34-lag.md) · **Deutsch** · [Nederlands](../nl/34-lag.md) · [Español](../es/34-lag.md) · [Português](../pt/34-lag.md)

[Interaktives Labor](../index.html#de/34-lag)

B17 misst um 10:00:50 Uhr die Temperatur. PostgreSQL speichert sie um 10:02:05 Uhr. Wie viel Zeit ist vergangen? Alle Zeitangaben beziehen sich auf denselben Tag und die Uhren sind auf UTC abgestimmt.

## 1. Versuch

Berechnen Sie das Alter in Sekunden beim ersten Einfügen.

```mermaid
sequenceDiagram
    participant S as Station
    participant K as Kafka
    participant D as IoARRData
    S->>K: Messzeit
    K->>D: raw.sensor
    D->>D: Erste Speicherung
```

| Fall | Messung / Einfügen |
| --- | --- |
| A | `10:00:02 / 10:00:17` |
| B | `10:00:50 / 10:02:05` |
| C | `10:01:13 / 10:02:13` |

Springt die Sekundenanzeige auf null, teilen Sie das Intervall an den Minutengrenzen und addieren Sie die Sekunden.

## 2. Musterlösung

**A → 15 · B → 75 · C → 60**

In A vergehen 15 Sekunden. In B zählen Sie 10 Sekunden bis zur nächsten vollen Minute, dann 60 und noch 5. Das ergibt 75 Sekunden. In C sind es genau 60. Das 95. Perzentil soll unter 60 Sekunden liegen. Um das zu prüfen, brauchen Sie die Daten aller 30 Tage.

## 3. Vertiefung

Prüfen Sie bei negativen Werten zuerst Zeitstempel und Uhrabweichung.

[Überwachung vom Browser bis PostgreSQL](04-operations.md)

---

← [Übung 4 · Fehlerbudget berechnen](33-budget.md) · [IoARR](README.md) · [Übung 6 · Wiederherstellungspunkt wählen](35-release.md) →
