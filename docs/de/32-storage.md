# Übung 3 · Version wiederherstellen

[ArchiDEAL](README.md) · [Français](../fr/32-storage.md) · [English](../en/32-storage.md) · **Deutsch** · [Nederlands](../nl/32-storage.md) · [Español](../es/32-storage.md) · [Português](../pt/32-storage.md)

[Interaktives Labor](../index.html#de/32-storage)

Ein Schlüssel in `media-derived` erhielt nacheinander 120, 84 und 96 Byte. Die Versionen heißen V1, V2 und V3.

## 1. Versuch

Geben Sie die gelesenen Bytes nach allen drei Schreibvorgängen an.

```mermaid
flowchart LR
  K["Gleicher S3-Schlüssel"] --> V1["V1 · 120 B"]
  V1 --> V2["V2 · 84 B"] --> V3["V3 · 96 B"]
  V3 --> L["Aktuelle Version"]
```

| Fall | S3-Abruf |
| --- | --- |
| A | `GET` |
| B | `GET versionId=V1` |
| C | `GET versionId=V2` |

Öffnen Sie Übung 3 im Offline-Labor. Sagen Sie jedes Ergebnis voraus und notieren Sie die verwendete Regel.

## 2. Musterlösung

**A → 96 · B → 120 · C → 84**

Ohne ID lesen Sie V3. V1 und V2 bleiben per ID abrufbar. Prüfen Sie auch die Prüfsumme.

## 3. Vertiefung

Stellen Sie V1 unter einem anderen Schlüssel bereit, um V3 zu erhalten. Bewahren Sie eine Kopie außerhalb des Hosts auf.

[Frühere Objektversion abrufen](13-rustfs.md)

---

← [Übung 2 · Konflikt erkennen](31-revisions.md) · [ArchiDEAL](README.md) · [Übung 4 · Fehlerbudget berechnen](33-budget.md) →
