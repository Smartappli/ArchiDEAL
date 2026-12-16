# TP 6 · Choisir un point de reprise

[IoARR](README.md) · **Français** · [English](../en/35-release.md) · [Deutsch](../de/35-release.md) · [Nederlands](../nl/35-release.md) · [Español](../es/35-release.md) · [Português](../pt/35-release.md)

[Laboratoire interactif](../index.html#fr/35-release)

Le site tombe en panne à 10 h UTC. Dans chaque cas, vous disposez de trois sauvegardes vérifiées, une pour PostgreSQL, une pour Kafka et une pour etcd. Les trois datent de l’heure indiquée sur la ligne.

## 1. Expérience

Combien des trois services respectent leur perte maximale de données (RPO) ? PostgreSQL et Kafka acceptent 5 minutes, etcd 60.

```mermaid
flowchart LR
  C["Copie vérifiée"] --> G
  G["Intervalle à comparer au RPO"] --> F["10:00 UTC"]
```

| Cas | Dernière copie UTC |
| --- | --- |
| A | `09:56` |
| B | `09:42` |
| C | `08:59` |

Pour chaque ligne, calculez une seule fois l’écart en minutes. Comparez-le à la limite de chaque service, puis comptez ceux qui la respectent.

## 2. Corrigé expliqué

**A → 3 · B → 1 · C → 0**

À 9 h 56, l’écart est de 4 minutes. Les trois services respectent leur objectif. À 9 h 42, les 18 minutes d’écart restent acceptables pour etcd seul. À 8 h 59, l’écart atteint 61 minutes. Signalez un dépassement pour les trois services.

## 3. Pour aller plus loin

Expliquez pourquoi une copie récente doit encore être restaurée et contrôlée avant de rouvrir les écritures.

[Sauvegarde et reprise](41-recovery.md)

---

← [TP 5 · Mesurer la fraîcheur](34-lag.md) · [IoARR](README.md) · [Paramètres, versions et commandes](40-config.md) →
