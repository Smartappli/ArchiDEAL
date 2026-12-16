# Practicum 4 · Een foutbudget berekenen

[IoARR](README.md) · [Français](../fr/33-budget.md) · [English](../en/33-budget.md) · [Deutsch](../de/33-budget.md) · **Nederlands** · [Español](../es/33-budget.md) · [Português](../pt/33-budget.md)

[Interactief lab](../index.html#nl/33-budget)

U bekijkt het APISIX-verkeer van de afgelopen 30 dagen. Het doel is dat 99,9% van de meegetelde verzoeken slaagt. Het eerste getal omvat alle antwoorden met 2xx, 3xx en 5xx. Het tweede telt alleen de 5xx-fouten.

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

Bereken eerst hoeveel fouten zijn toegestaan en trek daar de waargenomen fouten van af.

## 2. Uitwerking

**A → 6 · B → 27 · C → 0**

Per duizend verzoeken is één fout toegestaan. In A blijven er na 4 van de 10 fouten nog 6 over. In B zijn er 73 van de 100 gebruikt en blijven er 27 over. In C zijn er 54 fouten, 4 boven de grens van 50. De resterende marge is dus nul.

## 3. Verdieping

Wat blijft onzichtbaar? Een OIDC-storing kan verzoeken vóór APISIX blokkeren. Voeg een aparte aanmeldtest toe.

[Bewaking van browser tot PostgreSQL](04-operations.md)

---

← [Practicum 3 · Een versie herstellen](32-storage.md) · [IoARR](README.md) · [Practicum 5 · Actualiteit meten](34-lag.md) →
