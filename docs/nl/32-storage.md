# Practicum 3 · Een versie herstellen

[IoARR](README.md) · [Français](../fr/32-storage.md) · [English](../en/32-storage.md) · [Deutsch](../de/32-storage.md) · **Nederlands** · [Español](../es/32-storage.md) · [Português](../pt/32-storage.md)

[Interactief lab](../index.html#nl/32-storage)

Uw team heeft drie bestanden onder dezelfde sleutel in `media-derived` opgeslagen. V1 telt 120 bytes, V2 telt er 84 en V3 telt er 96. Een collega heeft het eerste bestand weer nodig.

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

Duid het verzoek aan waarmee u het oorspronkelijke bestand ophaalt. Ziet de volgende lezer daardoor een ander bestand?

## 2. Uitwerking

**A → 96 · B → 120 · C → 84**

Een GET zonder versie geeft het laatste bestand terug, V3 van 96 bytes. Met V1 krijgt u de oorspronkelijke 120 bytes en met V2 krijgt u 84 bytes. Controleer ook de hashwaarde voordat u het bestand doorgeeft.

## 3. Verdieping

Herstel V1 onder een andere sleutel zodat V3 behouden blijft. Bewaar een kopie buiten de host.

[Een eerdere objectversie terughalen](13-rustfs.md)

---

← [Practicum 2 · Een conflict herkennen](31-revisions.md) · [IoARR](README.md) · [Practicum 4 · Een foutbudget berekenen](33-budget.md) →
