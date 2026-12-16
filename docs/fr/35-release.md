# TP 6 · Choisir un point de reprise

[ArchiDEAL](README.md) · **Français** · [English](../en/35-release.md) · [Deutsch](../de/35-release.md) · [Nederlands](../nl/35-release.md) · [Español](../es/35-release.md) · [Português](../pt/35-release.md)

[Laboratoire interactif](../index.html#fr/35-release)

Une panne survient à 10 h 00 UTC. La dernière copie vérifiée de PostgreSQL, Kafka et etcd a la même heure dans chaque scénario.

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

Ouvrez le TP 6 dans le laboratoire hors ligne. Prédisez chaque résultat avant de le vérifier et notez la règle utilisée.

## 2. Corrigé expliqué

**A → 3 · B → 1 · C → 0**

Les écarts sont de 4, 18 et 61 minutes. Dans B seul etcd satisfait son RPO. Dans C il faut signaler les trois dépassements.

## 3. Pour aller plus loin

Expliquez pourquoi une copie récente doit encore être restaurée et contrôlée avant de rouvrir les écritures.

[Sauvegarde et reprise](41-recovery.md)

---

← [TP 5 · Mesurer la fraîcheur](34-lag.md) · [ArchiDEAL](README.md) · [Paramètres, versions et commandes](40-config.md) →
