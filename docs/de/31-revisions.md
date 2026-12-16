# Übung 2 · Konflikt erkennen

[ArchiDEAL](README.md) · [Français](../fr/31-revisions.md) · [English](../en/31-revisions.md) · **Deutsch** · [Nederlands](../nl/31-revisions.md) · [Español](../es/31-revisions.md) · [Português](../pt/31-revisions.md)

[Interaktives Labor](../index.html#de/31-revisions)

Ein Bediener sendet einen gültigen, autorisierten PATCH. Jede Zeile steht für ein anderes Gerät.

## 1. Versuch

Bestimmen Sie den HTTP-Code. Vergleichen Sie die aktuelle Revision mit dem Wert in `If-Match`.

```mermaid
flowchart TD
  A[PATCH] --> D{"Revision = If-Match?"}
  D --> M["Gleich · speichern"]
  D --> C["Konflikt · neu lesen"]
```

| Fall | Revision / If-Match |
| --- | --- |
| A | `1 / "1"` |
| B | `2 / "1"` |
| C | `2 / "3"` |

Öffnen Sie Übung 2 im Offline-Labor. Sagen Sie jedes Ergebnis voraus und notieren Sie die verwendete Regel.

## 2. Musterlösung

**A → 200 · B → 412 · C → 412**

Nur A stimmt überein. B ist veraltet, C greift vor. Der Server verlangt Gleichheit und behält bei einem Konflikt die Daten bei.

## 3. Vertiefung

Formulieren Sie eine Meldung. Bieten Sie an, den Eintrag vor dem Zusammenführen neu zu laden.

[Gerät ohne Änderungsverlust registrieren](11-registry.md)

---

← [Übung 1 · Wie viele Messwerte?](30-replay.md) · [ArchiDEAL](README.md) · [Übung 3 · Version wiederherstellen](32-storage.md) →
