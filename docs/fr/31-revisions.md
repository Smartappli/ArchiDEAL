# TP 2 · Diagnostiquer un conflit

[ArchiDEAL](README.md) · **Français** · [English](../en/31-revisions.md) · [Deutsch](../de/31-revisions.md) · [Nederlands](../nl/31-revisions.md) · [Español](../es/31-revisions.md) · [Português](../pt/31-revisions.md)

[Laboratoire interactif](../index.html#fr/31-revisions)

Un opérateur envoie un PATCH valide et autorisé. Chaque ligne représente un appareil différent.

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

Ouvrez le TP 2 dans le laboratoire hors ligne. Prédisez chaque résultat avant de le vérifier et notez la règle utilisée.

## 2. Corrigé expliqué

**A → 200 · B → 412 · C → 412**

Seul le cas A correspond. B est périmé et C anticipe une révision inexistante. Le serveur compare l’égalité exacte et conserve les données en cas de conflit.

## 3. Pour aller plus loin

Rédigez le message à afficher à l’autre opérateur. Proposez de relire la fiche avant de fusionner les changements.

[Enregistrer un appareil sans écraser une modification](11-registry.md)

---

← [TP 1 · Combien de relevés ?](30-replay.md) · [ArchiDEAL](README.md) · [TP 3 · Restaurer une version](32-storage.md) →
