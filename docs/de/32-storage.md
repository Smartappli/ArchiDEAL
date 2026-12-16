# Übung 3 · Version wiederherstellen

[IoARR](README.md) · [Français](../fr/32-storage.md) · [English](../en/32-storage.md) · **Deutsch** · [Nederlands](../nl/32-storage.md) · [Español](../es/32-storage.md) · [Português](../pt/32-storage.md)

[Interaktives Labor](../index.html#de/32-storage)

Ihr Team hat drei Dateien unter demselben Schlüssel in `media-derived` gespeichert. V1 hat 120 Byte, V2 hat 84 und V3 hat 96. Eine Kollegin braucht wieder die erste Datei.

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

Markieren Sie die Anfrage für die ursprüngliche Datei. Ändert sich dadurch, was die nächste Person beim Lesen erhält?

## 2. Musterlösung

**A → 96 · B → 120 · C → 84**

Ein GET ohne Versionsangabe liefert die letzte Datei, V3 mit 96 Byte. Mit V1 erhalten Sie die ursprünglichen 120 Byte, mit V2 sind es 84 Byte. Prüfen Sie vor der Weitergabe auch den Hashwert der Datei.

## 3. Vertiefung

Stellen Sie V1 unter einem anderen Schlüssel bereit, um V3 zu erhalten. Bewahren Sie eine Kopie außerhalb des Hosts auf.

[Frühere Objektversion abrufen](13-rustfs.md)

---

← [Übung 2 · Konflikt erkennen](31-revisions.md) · [IoARR](README.md) · [Übung 4 · Fehlerbudget berechnen](33-budget.md) →
