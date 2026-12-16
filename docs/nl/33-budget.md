# Practicum 4 · Een foutbudget berekenen

[ArchiDEAL](README.md) · [Français](../fr/33-budget.md) · [English](../en/33-budget.md) · [Deutsch](../de/33-budget.md) · **Nederlands** · [Español](../es/33-budget.md) · [Português](../pt/33-budget.md)

[Interactief lab](../index.html#nl/33-budget)

APISIX streeft over 30 dagen naar 99,9% geslaagde meetellende verzoeken. Tel 2xx, 3xx en 5xx.

## 1. Proef

Hoeveel fouten zijn er nog mogelijk? Vul nul in als het budget op is.

```mermaid
flowchart LR
  A["Meetellende verzoeken"] --> B["× 0.001"]
  B --> C["− 5xx"] --> R["Resterend budget"]
```

| Geval | Meetellende verzoeken / 5xx |
| --- | --- |
| A | `10000 / 4` |
| B | `100000 / 73` |
| C | `50000 / 54` |

Open practicum 4 in het offline lab. Voorspel elk resultaat voor de controle en noteer de gebruikte regel.

## 2. Uitwerking

**A → 6 · B → 27 · C → 0**

Vermenigvuldig het totaal met 0,001 en trek de fouten af. In C is het budget van 50 met 4 overschreden.

## 3. Verdieping

Wat blijft onzichtbaar? Een OIDC-storing kan verzoeken vóór APISIX blokkeren. Voeg een aparte aanmeldtest toe.

[Bewaking van browser tot PostgreSQL](04-operations.md)

---

← [Practicum 3 · Een versie herstellen](32-storage.md) · [ArchiDEAL](README.md) · [Practicum 5 · Actualiteit meten](34-lag.md) →
