# Utiliser la console opérateur

[ArchiDEAL](README.md) · **Français** · [English](../en/06-interface.md) · [Deutsch](../de/06-interface.md) · [Nederlands](../nl/06-interface.md) · [Español](../es/06-interface.md) · [Português](../pt/06-interface.md)

Après le démarrage de A, ouvrez la page d’accueil et sélectionnez un module dans la barre latérale. Conservez l’origine de la page et remplacez uniquement la partie après `#` pour accéder directement à un espace.

| Adresse locale | Action à essayer |
| --- | --- |
| `/#/modules/dealiot/devices` | Rechercher l’appareil par son identifiant et comparer sa révision. |
| `/#/modules/dealhost/deployments` | Comparer la version demandée à l’état observé. |
| `/#/modules/dealdata/datasets` | Repérer le catalogue et vérifier l’accès du compte. |

## Essai à deux onglets

1. Créez une station fictive dans DEALIoT. Ouvrez sa fiche dans deux onglets. Dans le premier, changez son état et enregistrez.

2. Dans le second, tentez de changer le nom sans recharger. Si la révision est périmée, comparez le conflit avec celui du tutoriel API. Rechargez avant de confirmer le retrait de cette seule station.

## Interpréter DEALHost

Publier les métadonnées d’une version crée une référence immuable. Le déploiement est une opération asynchrone distincte qui nécessite un environnement d’exécution configuré. Attendez l’état final et comparez la cible au résultat. Les journaux sont des extraits bornés. Le formulaire de configuration accepte des références logiques de secrets. Gardez les valeurs hors du navigateur.

[Enregistrer un appareil sans écraser une modification](11-registry.md) · [Accès, routes et isolation](03-access.md)

---

← [Préparer une décision de mise en service](05-production.md) · [ArchiDEAL](README.md) · [Première visite en local](10-start.md) →
