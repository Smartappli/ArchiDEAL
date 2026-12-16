# Übung 6 · Wiederherstellungspunkt wählen

[ArchiDEAL](README.md) · [Français](../fr/35-release.md) · [English](../en/35-release.md) · **Deutsch** · [Nederlands](../nl/35-release.md) · [Español](../es/35-release.md) · [Português](../pt/35-release.md)

[Interaktives Labor](../index.html#de/35-release)

Ein Ausfall tritt um 10:00 UTC ein. Die letzten geprüften Kopien von PostgreSQL, Kafka und etcd tragen je Fall denselben Zeitstempel.

## 1. Versuch

Wie viele Dienste halten das RPO ein? PostgreSQL und Kafka erlauben 5 Minuten, etcd 60.

```mermaid
flowchart LR
  C["Geprüfte Kopie"] --> G
  G["Abstand mit RPO vergleichen"] --> F["10:00 UTC"]
```

| Fall | Letzte Kopie UTC |
| --- | --- |
| A | `09:56` |
| B | `09:42` |
| C | `08:59` |

Öffnen Sie Übung 6 im Offline-Labor. Sagen Sie jedes Ergebnis voraus und notieren Sie die verwendete Regel.

## 2. Musterlösung

**A → 3 · B → 1 · C → 0**

Die Abstände betragen 4, 18 und 61 Minuten. In B erfüllt nur etcd das RPO. Melden Sie in C alle drei Überschreitungen.

## 3. Vertiefung

Warum sind trotz aktueller Kopie Wiederherstellung und Konsistenzprüfung erforderlich?

[Sicherung und Wiederherstellung](41-recovery.md)

---

← [Übung 5 · Aktualität messen](34-lag.md) · [ArchiDEAL](README.md) · [Einstellungen, Versionen und Befehle](40-config.md) →
