# Practicum 2 · Een conflict herkennen

[ArchiDEAL](README.md) · [Français](../fr/31-revisions.md) · [English](../en/31-revisions.md) · [Deutsch](../de/31-revisions.md) · **Nederlands** · [Español](../es/31-revisions.md) · [Português](../pt/31-revisions.md)

[Interactief lab](../index.html#nl/31-revisions)

Een beheerder verzendt een geldige, toegestane PATCH. Elke rij betreft een ander apparaat.

## 1. Proef

Voorspel de HTTP-code. Vergelijk de huidige revisie met de waarde van `If-Match`.

```mermaid
flowchart TD
  A[PATCH] --> D{"Revisie = If-Match?"}
  D --> M["Gelijk · schrijven"]
  D --> C["Conflict · herladen"]
```

| Geval | Revisie / If-Match |
| --- | --- |
| A | `1 / "1"` |
| B | `2 / "1"` |
| C | `2 / "3"` |

Open practicum 2 in het offline lab. Voorspel elk resultaat voor de controle en noteer de gebruikte regel.

## 2. Uitwerking

**A → 200 · B → 412 · C → 412**

Alleen A klopt. B is verouderd en C loopt vooruit. De server vereist gelijkheid en behoudt de gegevens bij een conflict.

## 3. Verdieping

Schrijf een melding. Stel voor het record opnieuw te laden vóór het samenvoegen.

[Een apparaat registreren zonder wijzigingen te verliezen](11-registry.md)

---

← [Practicum 1 · Hoeveel metingen?](30-replay.md) · [ArchiDEAL](README.md) · [Practicum 3 · Een versie herstellen](32-storage.md) →
