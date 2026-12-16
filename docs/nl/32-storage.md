# Practicum 3 · Een versie herstellen

[ArchiDEAL](README.md) · [Français](../fr/32-storage.md) · [English](../en/32-storage.md) · [Deutsch](../de/32-storage.md) · **Nederlands** · [Español](../es/32-storage.md) · [Português](../pt/32-storage.md)

[Interactief lab](../index.html#nl/32-storage)

Onder één sleutel in `media-derived` staan achtereenvolgens 120, 84 en 96 bytes. De versies heten V1, V2 en V3.

## 1. Proef

Geef het aantal gelezen bytes na de drie schrijfacties.

```mermaid
flowchart LR
  K["Dezelfde S3-sleutel"] --> V1["V1 · 120 B"]
  V1 --> V2["V2 · 84 B"] --> V3["V3 · 96 B"]
  V3 --> L["Huidige versie"]
```

| Geval | S3-lezing |
| --- | --- |
| A | `GET` |
| B | `GET versionId=V1` |
| C | `GET versionId=V2` |

Open practicum 3 in het offline lab. Voorspel elk resultaat voor de controle en noteer de gebruikte regel.

## 2. Uitwerking

**A → 96 · B → 120 · C → 84**

Zonder ID leest u V3. V1 en V2 blijven via hun ID beschikbaar. Controleer ook de hash.

## 3. Verdieping

Herstel V1 onder een andere sleutel zodat V3 behouden blijft. Bewaar een kopie buiten de host.

[Een eerdere objectversie terughalen](13-rustfs.md)

---

← [Practicum 2 · Een conflict herkennen](31-revisions.md) · [ArchiDEAL](README.md) · [Practicum 4 · Een foutbudget berekenen](33-budget.md) →
