# TP 2 · Diagnostiquer un conflit

[IoARR](README.md) · **Français** · [English](../en/31-revisions.md) · [Deutsch](../de/31-revisions.md) · [Nederlands](../nl/31-revisions.md) · [Español](../es/31-revisions.md) · [Português](../pt/31-revisions.md)

[Laboratoire interactif](../index.html#fr/31-revisions)

Vous avez modifié trois fiches d’appareils. Vous avez les droits nécessaires et chaque requête PATCH est valide. Quelqu’un a-t-il enregistré une modification entre-temps ?

## 1. Expérience

Prédisez le code HTTP. Comparez la révision actuelle à la valeur de `If-Match` entre guillemets.

```mermaid
flowchart TD
  A[PATCH] --> D{"Révision = If-Match ?"}
  D --> M["Accord · écrire"]
  D --> C["Conflit · relire"]
```

| Cas | Révision / If-Match |
| --- | --- |
| A | `1 / "1"` |
| B | `2 / "1"` |
| C | `2 / "3"` |

Regardez surtout le cas C. Que risquerait le serveur en acceptant une révision qu’il n’a pas encore créée ?

## 2. Corrigé expliqué

**A → 200 · B → 412 · C → 412**

Dans A, vous envoyez 1 et la fiche est encore à la révision 1. Le serveur enregistre la modification et répond 200. Dans B et C, la fiche est à la révision 2. Envoyer 1 ou 3 donne le même résultat, une réponse 412 et une fiche intacte.

## 3. Pour aller plus loin

Rédigez le message à afficher à l’autre opérateur. Proposez de relire la fiche avant de fusionner les changements.

[Enregistrer un appareil sans écraser une modification](11-registry.md)

---

← [TP 1 · Combien de relevés ?](30-replay.md) · [IoARR](README.md) · [TP 3 · Restaurer une version](32-storage.md) →
