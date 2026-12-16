# TP 3 · Restaurer une version

[IoARR](README.md) · **Français** · [English](../en/32-storage.md) · [Deutsch](../de/32-storage.md) · [Nederlands](../nl/32-storage.md) · [Español](../es/32-storage.md) · [Português](../pt/32-storage.md)

[Laboratoire interactif](../index.html#fr/32-storage)

Votre équipe a déposé trois fichiers sous la même clé dans `media-derived`. La version V1 contient 120 octets, V2 en contient 84 et V3 en contient 96. Une collègue vous demande de retrouver le premier fichier.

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

Entourez la requête qui permet de retrouver le fichier d’origine. Changera-t-elle ce que verra la prochaine personne ?

## 2. Corrigé expliqué

**A → 96 · B → 120 · C → 84**

Un simple GET renvoie le dernier fichier, V3 (96 octets). En précisant V1, vous retrouvez les 120 octets du premier fichier. V2 en renvoie 84. Vérifiez aussi l’empreinte du fichier avant de le transmettre.

## 3. Pour aller plus loin

Proposez une restauration dans une autre clé pour examiner V1 sans remplacer V3. Gardez une copie indépendante hors de l’hôte.

[Retrouver la version précédente d’un objet](13-rustfs.md)

---

← [TP 2 · Diagnostiquer un conflit](31-revisions.md) · [IoARR](README.md) · [TP 4 · Calculer un budget d’erreurs](33-budget.md) →
