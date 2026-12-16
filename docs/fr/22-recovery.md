# Atelier · Décider de la reprise après une panne

[ArchiDEAL](README.md) · **Français** · [English](../en/22-recovery.md) · [Deutsch](../de/22-recovery.md) · [Nederlands](../nl/22-recovery.md) · [Español](../es/22-recovery.md) · [Português](../pt/22-recovery.md)

**C · 60 min** — Exercice sur table sans accès au cluster. À 10 h 00 UTC, la région principale devient indisponible.

## Préparation · 10 min

Désignez responsable d’incident, responsable des données et observateur. Fournissez les dernières copies vérifiées de PostgreSQL à 09 h 57, Kafka à 09 h 51 et etcd à 09 h 20.

## Expérience · 25 min

[Examiner Kubernetes sans rien déployer](15-render.md) · [TP 4 · Calculer un budget d’erreurs](33-budget.md) · [TP 6 · Choisir un point de reprise](35-release.md) · [Sauvegarde et reprise](41-recovery.md)

Reconstituez la perte potentielle de chaque service. Dessinez la séquence de gel des écritures, de restauration isolée et de rapprochement des positions Kafka avec les lignes persistées.

## Revue croisée · 15 min

L’observateur annonce que l’interface répond en HTTP 200. Refusez la reprise immédiate. Kafka accuse neuf minutes de retard pour une limite de cinq. Recherchez une copie plus récente et chiffrez les événements manquants.

## Livrable · 10 min

Rédigez une décision horodatée avec les écarts, les vérifications manquantes, l’autorité de décision et la prochaine heure de revue.

| Critère | Points |
| --- | --- |
| Résultat reproductible avec version et environnement | 4 |
| Preuve vérifiable, sans identifiant secret | 3 |
| Cause expliquée, limites et remise en état | 3 |

---

← [Atelier · Enquêter sur une caméra muette](21-streaming.md) · [ArchiDEAL](README.md) · [TP 1 · Combien de relevés ?](30-replay.md) →
