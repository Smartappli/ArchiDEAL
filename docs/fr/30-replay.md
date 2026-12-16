# TP 1 · Combien de relevés ?

[ArchiDEAL](README.md) · **Français** · [English](../en/30-replay.md) · [Deutsch](../de/30-replay.md) · [Nederlands](../nl/30-replay.md) · [Español](../es/30-replay.md) · [Português](../pt/30-replay.md)

[Laboratoire interactif](../index.html#fr/30-replay)

Un appareil retransmet après une perte de connexion. Une lettre désigne un événement complet. Les occurrences d’une lettre sont strictement identiques et deux lettres différentes ont des contenus distincts.

## 1. Expérience

Calculez le nombre de lignes persistées par cas en partant d’une table vide. Comptez aussi les livraisons.

```mermaid
flowchart LR
  X["Livraison"] --> K[Kafka]
  K --> D{"Déjà persisté ?"}
  D --> Y["Oui · conserver"]
  D --> N["Non · insérer"]
```

| Cas | Livraisons MQTT |
| --- | --- |
| A | `X X` |
| B | `X Y X` |
| C | `Y X Y Z Y` |

Ouvrez le TP 1 dans le laboratoire hors ligne. Prédisez chaque résultat avant de le vérifier et notez la règle utilisée.

## 2. Corrigé expliqué

**A → 1 · B → 2 · C → 3**

Dans B, trois livraisons transportent deux événements. La seconde occurrence de X ne crée aucune ligne. Dans C, Z ajoute une mesure malgré les répétitions de Y.

## 3. Pour aller plus loin

Rejouez le GPS du tutoriel sans reconstruire le message. Expliquez pourquoi modifier uniquement l’heure ne constitue plus un rejeu identique.

[Publier une position et une température](12-events.md)

---

← [Atelier · Décider de la reprise après une panne](22-recovery.md) · [ArchiDEAL](README.md) · [TP 2 · Diagnostiquer un conflit](31-revisions.md) →
