# Übung 1 · Wie viele Messwerte?

[IoARR](README.md) · [Français](../fr/30-replay.md) · [English](../en/30-replay.md) · **Deutsch** · [Nederlands](../nl/30-replay.md) · [Español](../es/30-replay.md) · [Português](../pt/30-replay.md)

[Interaktives Labor](../index.html#de/30-replay)

B17 verliert die Verbindung und sendet einige Messwerte erneut. Jeder Buchstabe steht für ein vollständiges Ereignis. Zwei X enthalten genau dieselben Daten. Y und Z stehen jeweils für eine andere Messung.

## 1. Versuch

Berechnen Sie je Fall die Anzahl gespeicherter Zeilen bei leerer Tabelle. Zählen Sie Zustellungen getrennt.

```mermaid
flowchart LR
  X["Zustellung"] --> K[Kafka]
  K --> D{"Bereits gespeichert?"}
  D --> Y["Ja · behalten"]
  D --> N["Nein · einfügen"]
```

| Fall | MQTT-Zustellungen |
| --- | --- |
| A | `X X` |
| B | `X Y X` |
| C | `Y X Y Z Y` |

Streichen Sie in jeder Zeile die Wiederholungen eines Buchstabens durch.

## 2. Musterlösung

**A → 1 · B → 2 · C → 3**

In A wird X einmal gespeichert. In B empfangen Sie X, Y und nochmals X. Das ergibt zwei Zeilen. Die fünf Nachrichten in C enthalten drei verschiedene Messungen, Y, X und Z.

## 3. Vertiefung

Wiederholen Sie das GPS-Ereignis unverändert. Erklären Sie, warum eine Zeitänderung die identische Wiederholung verhindert.

[Position und Temperatur senden](12-events.md)

---

← [Workshop · Wiederanlauf freigeben](22-recovery.md) · [IoARR](README.md) · [Übung 2 · Konflikt erkennen](31-revisions.md) →
