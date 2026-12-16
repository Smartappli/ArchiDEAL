# Practicum 5 · Actualiteit meten

[IoARR](README.md) · [Français](../fr/34-lag.md) · [English](../en/34-lag.md) · [Deutsch](../de/34-lag.md) · **Nederlands** · [Español](../es/34-lag.md) · [Português](../pt/34-lag.md)

[Interactief lab](../index.html#nl/34-lag)

B17 mat om 10.00.50 uur de temperatuur. PostgreSQL sloeg de meting op om 10.02.05 uur. Hoeveel tijd zat daartussen? Alle tijdstippen vallen op dezelfde dag en de klokken zijn gesynchroniseerd op UTC.

## 1. Proef

Bereken de leeftijd in seconden bij de eerste opslag.

```mermaid
sequenceDiagram
    participant S as Station
    participant K as Kafka
    participant D as IoARRData
    S->>K: Meettijd
    K->>D: raw.sensor
    D->>D: Eerste opslag
```

| Geval | Meting / opslag |
| --- | --- |
| A | `10:00:02 / 10:00:17` |
| B | `10:00:50 / 10:02:05` |
| C | `10:01:13 / 10:02:13` |

Springt de secondenteller terug naar nul? Splits het interval dan op de minuutgrenzen en tel de seconden bij elkaar op.

## 2. Uitwerking

**A → 15 · B → 75 · C → 60**

In A duurt het 15 seconden. Tel in B eerst 10 seconden tot de volgende minuut, dan 60 en nog eens 5. Dat is samen 75 seconden. In C duurt het precies 60 seconden. Het 95e percentiel moet onder 60 seconden liggen. Om dat te beoordelen hebt u de gegevens van alle 30 dagen nodig.

## 3. Verdieping

Controleer bij negatieve leeftijden eerst tijdstempel en klokafwijking.

[Bewaking van browser tot PostgreSQL](04-operations.md)

---

← [Practicum 4 · Een foutbudget berekenen](33-budget.md) · [IoARR](README.md) · [Practicum 6 · Een herstelpunt kiezen](35-release.md) →
