# TP 5 · Mesurer la fraîcheur

[IoARR](README.md) · **Français** · [English](../en/34-lag.md) · [Deutsch](../de/34-lag.md) · [Nederlands](../nl/34-lag.md) · [Español](../es/34-lag.md) · [Português](../pt/34-lag.md)

[Laboratoire interactif](../index.html#fr/34-lag)

B17 a mesuré la température à 10 h 00 min 50 s. PostgreSQL l’a enregistrée à 10 h 02 min 05 s. Combien de temps s’est écoulé ? Les trois cas se déroulent le même jour, avec des horloges synchronisées en UTC.

## 1. Expérience

Calculez l’âge de chaque mesure à la première insertion, en secondes.

```mermaid
sequenceDiagram
    participant S as Station
    participant K as Kafka
    participant D as IoARRData
    S->>K: Heure de mesure
    K->>D: raw.sensor
    D->>D: Heure de première insertion
```

| Cas | Mesure / insertion |
| --- | --- |
| A | `10:00:02 / 10:00:17` |
| B | `10:00:50 / 10:02:05` |
| C | `10:01:13 / 10:02:13` |

Quand le compteur des secondes repasse à zéro, découpez le délai en minutes et secondes, puis faites la somme en secondes.

## 2. Corrigé expliqué

**A → 15 · B → 75 · C → 60**

Dans A, le délai est de 15 secondes. Dans B, comptez 10 secondes jusqu’à la minute suivante, puis 60, puis 5. Vous obtenez 75 secondes. Dans C, le délai est de 60 secondes exactement. L’objectif fixe le 95ᵉ percentile sous 60 secondes. Pour l’évaluer, il faut les données des 30 jours.

## 3. Pour aller plus loin

Si l’âge devient négatif, vérifiez l’horodatage source et la dérive de l’horloge avant d’incriminer Kafka.

[Superviser du navigateur à PostgreSQL](04-operations.md)

---

← [TP 4 · Calculer un budget d’erreurs](33-budget.md) · [IoARR](README.md) · [TP 6 · Choisir un point de reprise](35-release.md) →
