# Übung 1 · Wie viele Messwerte?

[ArchiDEAL](README.md) · [Français](../fr/30-replay.md) · [English](../en/30-replay.md) · **Deutsch** · [Nederlands](../nl/30-replay.md) · [Español](../es/30-replay.md) · [Português](../pt/30-replay.md)

[Interaktives Labor](../index.html#de/30-replay)

Nach einem Verbindungsabbruch sendet ein Gerät erneut. Ein Buchstabe steht für ein Ereignis. Gleiche Buchstaben sind identisch, verschiedene haben unterschiedliche Nutzdaten.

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

Öffnen Sie Übung 1 im Offline-Labor. Sagen Sie jedes Ergebnis voraus und notieren Sie die verwendete Regel.

## 2. Musterlösung

**A → 1 · B → 2 · C → 3**

In B enthalten drei Zustellungen zwei Ereignisse. Das zweite X fügt keine Zeile hinzu. In C ergänzt Z trotz wiederholtem Y einen Messwert.

## 3. Vertiefung

Wiederholen Sie das GPS-Ereignis unverändert. Erklären Sie, warum eine Zeitänderung die identische Wiederholung verhindert.

[Position und Temperatur senden](12-events.md)

---

← [Workshop · Wiederanlauf freigeben](22-recovery.md) · [ArchiDEAL](README.md) · [Übung 2 · Konflikt erkennen](31-revisions.md) →
