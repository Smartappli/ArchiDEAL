# Atelier · Réception d’une station de terrain

[IoARR](README.md) · **Français** · [English](../en/20-field.md) · [Deutsch](../de/20-field.md) · [Nederlands](../nl/20-field.md) · [Español](../es/20-field.md) · [Português](../pt/20-field.md)

**A · 60 min** — Vous venez d’installer B17 sur le terrain. Après une coupure, la station renvoie sa position GPS. Avant que l’équipe de recherche utilise les données, montrez-lui comment vérifier si la position a été comptée deux fois.

## Préparation · 10 min

Par binôme, démarrez A et notez le commit, le port et l’heure UTC. Une personne publie, l’autre prédit les résultats et contrôle les lectures.

## Expérience · 25 min

[Enregistrer un appareil sans écraser une modification](11-registry.md) · [Publier une position et une température](12-events.md) · [TP 1 · Combien de relevés ?](30-replay.md) · [TP 2 · Diagnostiquer un conflit](31-revisions.md)

Créez un appareil d’exercice et simulez le conflit de révision. Publiez ensuite les deux mesures avec l’identifiant du tutoriel MQTT. Notez séparément les deux identifiants. Le registre et l’ingestion sont deux contrôles indépendants.

## Revue croisée · 15 min

Inversez les rôles. Avant de renvoyer la position, annoncez le nombre de lignes attendu. Comparez les sujets MQTT, les topics Kafka, les réponses HTTP et les lignes enregistrées. La page d’accueil répond avec le code 200. Est-ce suffisant pour affirmer que la position est enregistrée ?

## Livrable · 10 min

Remettez un tableau avant/après avec trois publications, deux mesures et le conflit 412. Retirez la fiche de test puis lancez `make down`.

| Critère | Points |
| --- | --- |
| Résultat reproductible avec version et environnement | 4 |
| Preuve vérifiable, sans identifiant secret | 3 |
| Cause expliquée, limites et remise en état | 3 |

---

← [Intégrer une source GPS par HTTP](16-http.md) · [IoARR](README.md) · [Atelier · Enquêter sur une caméra muette](21-streaming.md) →
