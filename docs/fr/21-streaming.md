# Atelier · Enquêter sur une caméra muette

[ArchiDEAL](README.md) · **Français** · [English](../en/21-streaming.md) · [Deutsch](../de/21-streaming.md) · [Nederlands](../nl/21-streaming.md) · [Español](../es/21-streaming.md) · [Português](../pt/21-streaming.md)

**B · 60 min** — Les capteurs répondent, mais une caméra ne produit aucune vidéo exploitable. Distinguez l’erreur de contrat d’une indisponibilité du stockage.

## Préparation · 10 min

Répartissez les rôles entre acquisition, traitement et stockage. Préparez B avant l’atelier et dessinez le trajet attendu de chaque message.

## Expérience · 25 min

[Retrouver la version précédente d’un objet](13-rustfs.md) · [Suivre un traitement Flink jusqu’au stockage](14-stream.md) · [TP 3 · Restaurer une version](32-storage.md) · [TP 5 · Mesurer la fraîcheur](34-lag.md)

Lancez le test Flink. Relevez les champs absents dans `dlq.events`, le `source_event_id` du capteur et le chemin du dernier checkpoint. Contrôlez les quatre séries `UP` pendant le job.

## Revue croisée · 15 min

Le rejet signale notamment `bucket`, `format` et `object_key` manquants. Demandez à l’équipe stockage quelle preuve confirme l’écriture réelle. Une lecture S3 et le checkpoint complété sont deux indices distincts.

## Livrable · 10 min

Livrez une chronologie et un exemple de métadonnées à corriger côté producteur. Conservez le rejet original et arrêtez la pile B.

| Critère | Points |
| --- | --- |
| Résultat reproductible avec version et environnement | 4 |
| Preuve vérifiable, sans identifiant secret | 3 |
| Cause expliquée, limites et remise en état | 3 |

---

← [Atelier · Réception d’une station de terrain](20-field.md) · [ArchiDEAL](README.md) · [Atelier · Décider de la reprise après une panne](22-recovery.md) →
