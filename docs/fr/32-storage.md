# TP 3 · Restaurer une version

[ArchiDEAL](README.md) · **Français** · [English](../en/32-storage.md) · [Deutsch](../de/32-storage.md) · [Nederlands](../nl/32-storage.md) · [Español](../es/32-storage.md) · [Português](../pt/32-storage.md)

[Laboratoire interactif](../index.html#fr/32-storage)

Une clé de `media-derived` a reçu trois objets successifs de 120, 84 et 96 octets. On appelle leurs versions V1, V2, V3.

## 1. Expérience

Indiquez le nombre d’octets renvoyés par chaque lecture après les trois écritures.

```mermaid
flowchart LR
  K["Même clé S3"] --> V1["V1 · 120 B"]
  V1 --> V2["V2 · 84 B"] --> V3["V3 · 96 B"]
  V3 --> L["Version actuelle"]
```

| Cas | Lecture S3 |
| --- | --- |
| A | `GET` |
| B | `GET versionId=V1` |
| C | `GET versionId=V2` |

Ouvrez le TP 3 dans le laboratoire hors ligne. Prédisez chaque résultat avant de le vérifier et notez la règle utilisée.

## 2. Corrigé expliqué

**A → 96 · B → 120 · C → 84**

Sans identifiant on lit V3. V1 et V2 restent accessibles par leur identifiant. En pratique, vérifiez aussi l’empreinte des données.

## 3. Pour aller plus loin

Proposez une restauration dans une autre clé pour examiner V1 sans remplacer V3. Gardez une copie indépendante hors de l’hôte.

[Retrouver la version précédente d’un objet](13-rustfs.md)

---

← [TP 2 · Diagnostiquer un conflit](31-revisions.md) · [ArchiDEAL](README.md) · [TP 4 · Calculer un budget d’erreurs](33-budget.md) →
