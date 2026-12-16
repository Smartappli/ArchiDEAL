# Practicum 5 · Actualiteit meten

[ArchiDEAL](README.md) · [Français](../fr/34-lag.md) · [English](../en/34-lag.md) · [Deutsch](../de/34-lag.md) · **Nederlands** · [Español](../es/34-lag.md) · [Português](../pt/34-lag.md)

[Interactief lab](../index.html#nl/34-lag)

De klokken lopen synchroon op UTC. Alle metingen zijn van dezelfde dag.

## 1. Proef

Bereken de leeftijd in seconden bij de eerste opslag.

```mermaid
sequenceDiagram
    participant S as Station
    participant K as Kafka
    participant D as DEALData
    S->>K: Meettijd
    K->>D: raw.sensor
    D->>D: Eerste opslag
```

| Geval | Meting / opslag |
| --- | --- |
| A | `10:00:02 / 10:00:17` |
| B | `10:00:50 / 10:02:05` |
| C | `10:01:13 / 10:02:13` |

Open practicum 5 in het offline lab. Voorspel elk resultaat voor de controle en noteer de gebruikte regel.

## 2. Uitwerking

**A → 15 · B → 75 · C → 60**

B overschrijdt een minuutgrens. C duurt precies 60 seconden. Het p95-doel is minder dan 60 seconden. Drie metingen bewijzen geen resultaat over 30 dagen.

## 3. Verdieping

Controleer bij negatieve leeftijden eerst tijdstempel en klokafwijking.

[Bewaking van browser tot PostgreSQL](04-operations.md)

---

← [Practicum 4 · Een foutbudget berekenen](33-budget.md) · [ArchiDEAL](README.md) · [Practicum 6 · Een herstelpunt kiezen](35-release.md) →
