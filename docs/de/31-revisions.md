# Übung 2 · Konflikt erkennen

[IoARR](README.md) · [Français](../fr/31-revisions.md) · [English](../en/31-revisions.md) · **Deutsch** · [Nederlands](../nl/31-revisions.md) · [Español](../es/31-revisions.md) · [Português](../pt/31-revisions.md)

[Interaktives Labor](../index.html#de/31-revisions)

Sie haben drei Geräteeinträge bearbeitet. Sie dürfen alle drei ändern und jede PATCH-Anfrage ist gültig. Hat in der Zwischenzeit jemand eine Änderung gespeichert?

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

Schauen Sie genau auf C. Darf der Server eine Revision akzeptieren, die es noch gar nicht gibt?

## 2. Musterlösung

**A → 200 · B → 412 · C → 412**

In A senden Sie 1 und der Eintrag hat noch die Revision 1. Der Server speichert die Änderung und antwortet mit 200. In B und C gilt Revision 2. Bei 1 und bei 3 antwortet der Server mit 412 und lässt den Eintrag unverändert.

## 3. Vertiefung

Formulieren Sie eine Meldung. Bieten Sie an, den Eintrag vor dem Zusammenführen neu zu laden.

[Gerät ohne Änderungsverlust registrieren](11-registry.md)

---

← [Übung 1 · Wie viele Messwerte?](30-replay.md) · [IoARR](README.md) · [Übung 3 · Version wiederherstellen](32-storage.md) →
