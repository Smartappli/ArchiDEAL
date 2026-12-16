# Übung 6 · Wiederherstellungspunkt wählen

[IoARR](README.md) · [Français](../fr/35-release.md) · [English](../en/35-release.md) · **Deutsch** · [Nederlands](../nl/35-release.md) · [Español](../es/35-release.md) · [Português](../pt/35-release.md)

[Interaktives Labor](../index.html#de/35-release)

Der Standort fällt um 10 Uhr UTC aus. Für jeden Fall liegen drei geprüfte Sicherungen vor, je eine für PostgreSQL, Kafka und etcd. Für alle drei gilt die Uhrzeit in der jeweiligen Zeile.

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

Berechnen Sie den Abstand in Minuten einmal pro Zeile. Vergleichen Sie ihn mit jedem Grenzwert und zählen Sie die Dienste, die ihr Ziel einhalten.

## 2. Musterlösung

**A → 3 · B → 1 · C → 0**

Um 09:56 Uhr beträgt die Lücke 4 Minuten. Alle drei Dienste halten ihr Ziel ein. Um 09:42 Uhr sind es 18 Minuten. Nur etcd bleibt innerhalb seines Grenzwerts. Um 08:59 Uhr beträgt die Lücke 61 Minuten. Melden Sie die Überschreitung für alle drei Dienste.

## 3. Vertiefung

Warum sind trotz aktueller Kopie Wiederherstellung und Konsistenzprüfung erforderlich?

[Sicherung und Wiederherstellung](41-recovery.md)

---

← [Übung 5 · Aktualität messen](34-lag.md) · [IoARR](README.md) · [Einstellungen, Versionen und Befehle](40-config.md) →
