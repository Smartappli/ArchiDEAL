# TP 1 · Combien de relevés ?

[IoARR](README.md) · **Français** · [English](../en/30-replay.md) · [Deutsch](../de/30-replay.md) · [Nederlands](../nl/30-replay.md) · [Español](../es/30-replay.md) · [Português](../pt/30-replay.md)

[Laboratoire interactif](../index.html#fr/30-replay)

B17 perd la connexion et renvoie certaines mesures. Chaque lettre représente un événement complet. Deux X contiennent exactement les mêmes données. Y et Z correspondent chacun à une autre mesure.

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

Sur chaque ligne, gardez la première occurrence de chaque lettre et barrez les suivantes.

## 2. Corrigé expliqué

**A → 1 · B → 2 · C → 3**

Dans le cas A, X n’occupe qu’une ligne. Dans B, vous recevez X, puis Y, puis de nouveau X. Deux lignes suffisent. Dans C, les cinq messages contiennent trois mesures distinctes, Y, X et Z.

## 3. Pour aller plus loin

Rejouez le GPS du tutoriel sans reconstruire le message. Expliquez pourquoi modifier uniquement l’heure ne constitue plus un rejeu identique.

[Publier une position et une température](12-events.md)

---

← [Atelier · Décider de la reprise après une panne](22-recovery.md) · [IoARR](README.md) · [TP 2 · Diagnostiquer un conflit](31-revisions.md) →
