# Atelier · Décider de la reprise après une panne

[IoARR](README.md) · **Français** · [English](../en/22-recovery.md) · [Deutsch](../de/22-recovery.md) · [Nederlands](../nl/22-recovery.md) · [Español](../es/22-recovery.md) · [Português](../pt/22-recovery.md)

**C · 60 min** — À 10 h UTC, la région principale tombe en panne. L’équipe souhaite reprendre les écritures. De quelles preuves avez-vous besoin pour donner votre accord ? Reconstituez l’incident sur papier, sans accès au cluster.

## Préparation · 10 min

Désignez responsable d’incident, responsable des données et observateur. Fournissez les dernières copies vérifiées de PostgreSQL à 09 h 57, Kafka à 09 h 51 et etcd à 09 h 20.

## Expérience · 25 min

[Examiner Kubernetes sans rien déployer](15-render.md) · [TP 4 · Calculer un budget d’erreurs](33-budget.md) · [TP 6 · Choisir un point de reprise](35-release.md) · [Sauvegarde et reprise](41-recovery.md)

Reconstituez la perte potentielle de chaque service. Dessinez la séquence de gel des écritures, de restauration isolée et de rapprochement des positions Kafka avec les lignes persistées.

## Revue croisée · 15 min

La personne qui observe l’exercice rouvre la console et annonce un code HTTP 200. Reprenez-vous les écritures ? Attendez. La copie Kafka date de neuf minutes, soit quatre de plus que la limite convenue. Cherchez une copie plus récente et comptez les événements encore manquants.

## Livrable · 10 min

Rédigez une décision horodatée avec les écarts, les vérifications manquantes, l’autorité de décision et la prochaine heure de revue.

| Critère | Points |
| --- | --- |
| Résultat reproductible avec version et environnement | 4 |
| Preuve vérifiable, sans identifiant secret | 3 |
| Cause expliquée, limites et remise en état | 3 |

---

← [Atelier · Enquêter sur une caméra muette](21-streaming.md) · [IoARR](README.md) · [TP 1 · Combien de relevés ?](30-replay.md) →
