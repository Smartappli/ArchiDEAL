# TP 4 · Calculer un budget d’erreurs

[IoARR](README.md) · **Français** · [English](../en/33-budget.md) · [Deutsch](../de/33-budget.md) · [Nederlands](../nl/33-budget.md) · [Español](../es/33-budget.md) · [Português](../pt/33-budget.md)

[Laboratoire interactif](../index.html#fr/33-budget)

Vous examinez 30 jours de trafic APISIX. L’objectif est de réussir 99,9 % des requêtes retenues. Le premier nombre regroupe les réponses 2xx, 3xx et 5xx. Le second compte uniquement les erreurs 5xx.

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

Calculez d’abord le nombre d’erreurs admissibles, puis retirez celles que vous avez déjà observées.

## 2. Corrigé expliqué

**A → 6 · B → 27 · C → 0**

Comptez une erreur permise pour mille requêtes. Dans A, il en reste 6 sur 10 après les 4 erreurs observées. Dans B, il en reste 27 sur 100 après 73 erreurs. Dans C, les 54 erreurs dépassent de 4 la limite de 50. La marge restante est donc nulle.

## 3. Pour aller plus loin

Quel incident échappe à ce calcul ? Une panne de connexion OIDC peut bloquer le trafic avant APISIX. Ajoutez un contrôle de connexion séparé.

[Superviser du navigateur à PostgreSQL](04-operations.md)

---

← [TP 3 · Restaurer une version](32-storage.md) · [IoARR](README.md) · [TP 5 · Mesurer la fraîcheur](34-lag.md) →
