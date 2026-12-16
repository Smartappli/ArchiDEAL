# Practicum 2 · Een conflict herkennen

[IoARR](README.md) · [Français](../fr/31-revisions.md) · [English](../en/31-revisions.md) · [Deutsch](../de/31-revisions.md) · **Nederlands** · [Español](../es/31-revisions.md) · [Português](../pt/31-revisions.md)

[Interactief lab](../index.html#nl/31-revisions)

U hebt drie apparaatfiches bewerkt. U mag ze alle drie wijzigen en elk PATCH-verzoek is geldig. Heeft iemand intussen een wijziging opgeslagen?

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

Kijk vooral naar C. Kan de server veilig een revisie aanvaarden die nog niet bestaat?

## 2. Uitwerking

**A → 200 · B → 412 · C → 412**

In A stuurt u 1 en staat de fiche nog op revisie 1. De server slaat de wijziging op en antwoordt met 200. In B en C is de huidige revisie 2. Zowel 1 als 3 levert code 412 op en de fiche blijft ongewijzigd.

## 3. Verdieping

Schrijf een melding. Stel voor het record opnieuw te laden vóór het samenvoegen.

[Een apparaat registreren zonder wijzigingen te verliezen](11-registry.md)

---

← [Practicum 1 · Hoeveel metingen?](30-replay.md) · [IoARR](README.md) · [Practicum 3 · Een versie herstellen](32-storage.md) →
