# TP 5 · Mesurer la fraîcheur

[ArchiDEAL](README.md) · **Français** · [English](../en/34-lag.md) · [Deutsch](../de/34-lag.md) · [Nederlands](../nl/34-lag.md) · [Español](../es/34-lag.md) · [Português](../pt/34-lag.md)

[Laboratoire interactif](../index.html#fr/34-lag)

Les horloges sont synchronisées en UTC. Les trois mesures appartiennent au même jour.

## 1. Expérience

Calculez l’âge de chaque mesure à la première insertion, en secondes.

```mermaid
sequenceDiagram
    participant S as Station
    participant K as Kafka
    participant D as DEALData
    S->>K: Heure de mesure
    K->>D: raw.sensor
    D->>D: Heure de première insertion
```

| Cas | Mesure / insertion |
| --- | --- |
| A | `10:00:02 / 10:00:17` |
| B | `10:00:50 / 10:02:05` |
| C | `10:01:13 / 10:02:13` |

Ouvrez le TP 5 dans le laboratoire hors ligne. Prédisez chaque résultat avant de le vérifier et notez la règle utilisée.

## 2. Corrigé expliqué

**A → 15 · B → 75 · C → 60**

B traverse un changement de minute. C atteint exactement 60 secondes. L’objectif p95 est strictement inférieur à 60 secondes. Trois points isolés ne suffisent pas à évaluer 30 jours.

## 3. Pour aller plus loin

Si l’âge devient négatif, vérifiez l’horodatage source et la dérive de l’horloge avant d’incriminer Kafka.

[Superviser du navigateur à PostgreSQL](04-operations.md)

---

← [TP 4 · Calculer un budget d’erreurs](33-budget.md) · [ArchiDEAL](README.md) · [TP 6 · Choisir un point de reprise](35-release.md) →
