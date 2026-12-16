# TP 4 · Calculer un budget d’erreurs

[ArchiDEAL](README.md) · **Français** · [English](../en/33-budget.md) · [Deutsch](../de/33-budget.md) · [Nederlands](../nl/33-budget.md) · [Español](../es/33-budget.md) · [Português](../pt/33-budget.md)

[Laboratoire interactif](../index.html#fr/33-budget)

Sur 30 jours, l’objectif APISIX est de 99,9 % de requêtes admissibles sans erreur. Comptez les réponses 2xx, 3xx et 5xx.

## 1. Expérience

Combien d’erreurs supplémentaires sont possibles sans dépasser le budget ? En cas de dépassement, saisissez zéro.

```mermaid
flowchart LR
  A["Requêtes admissibles"] --> B["× 0.001"]
  B --> C["− 5xx"] --> R["Budget restant"]
```

| Cas | Requêtes admissibles / 5xx |
| --- | --- |
| A | `10000 / 4` |
| B | `100000 / 73` |
| C | `50000 / 54` |

Ouvrez le TP 4 dans le laboratoire hors ligne. Prédisez chaque résultat avant de le vérifier et notez la règle utilisée.

## 2. Corrigé expliqué

**A → 6 · B → 27 · C → 0**

Multipliez le total par 0,001 et soustrayez les erreurs. Dans C, le budget de 50 est dépassé de 4.

## 3. Pour aller plus loin

Quel incident échappe à ce calcul ? Une panne de connexion OIDC peut bloquer le trafic avant APISIX. Ajoutez un contrôle de connexion séparé.

[Superviser du navigateur à PostgreSQL](04-operations.md)

---

← [TP 3 · Restaurer une version](32-storage.md) · [ArchiDEAL](README.md) · [TP 5 · Mesurer la fraîcheur](34-lag.md) →
