# IoARRInterface

[English](README.md) · **Français** · [Deutsch](README.de.md) · [Nederlands](README.nl.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![GitHub Pages](https://img.shields.io/badge/docs-IoARR-006451)](https://smartappli.github.io/IoARR/)

[IoARR](../../README.fr.md) · [Manuel](https://smartappli.github.io/IoARR/fr/) · [TP interactifs](https://smartappli.github.io/IoARR/lab.html#fr/31-revisions)

Dans IoARRInterface, vous pouvez retrouver une station, suivre un déploiement ou rechercher un jeu de données. La console transmet chaque requête au module qui gère les données concernées. La liste ci-dessous vous aide à identifier l’API à consulter.

- [IoARRHost](../IoARRHost/README.fr.md) — catalogue des applications, métadonnées de version immuables, réconciliation asynchrone sur Kubernetes, routes APISIX et contrôles de santé.
- [IoARRIoT](../IoARRIoT/README.fr.md) — appareils, télémétrie et opérations en périphérie.
- [IoARRData](../IoARRData/README.fr.md) — ingestion, catalogage et traçabilité des données.
- [IoARRInterface](../../docs/fr/06-interface.md) — navigation entre les opérations proposées par chaque API.

## Technologies

La console utilise Vite, React et TypeScript. Une feuille de style globale adapte la mise en page à la taille de l’écran.

## Développement local

Exécutez les commandes suivantes dans `components/IoARRInterface`.

```bash
npm install
npm run dev
```

Ouvrez [http://127.0.0.1:5173](http://127.0.0.1:5173).

## Tests et intégration continue

```bash
npm run typecheck
npm run test:unit
npm run test:integration
npm run test:coverage
npm run build
```

Les tests unitaires couvrent les sondes, le client API de même origine, les échecs d’authentification et la normalisation des erreurs. Les tests d’intégration affichent la console React avec des réponses contrôlées des trois services. Ils vérifient la navigation, la lecture et l’écriture sans exposer de jeton Bearer au code du navigateur.

Après la compilation, démarrez le serveur de prévisualisation sur le port `4173`.

```bash
npm run preview -- --host 127.0.0.1
```

Dans un deuxième terminal, activez votre environnement virtuel Python et lancez Selenium. GitHub Actions vérifie aussi les types, les tests et la compilation pour les demandes de fusion et les envois vers `main`.

```bash
python -m pip install -r requirements-e2e.txt
npm run test:selenium
```

## Services locaux des modules

Configurez chaque module selon son README. Depuis `components/IoARRInterface`, exécutez chaque paire de commandes dans une fenêtre PowerShell séparée. Si une API s’arrête, la console reste accessible et affiche sa sonde hors ligne.

```powershell
Set-Location ../IoARRHost
docker compose up

Set-Location ../IoARRIoT
docker compose -f docker-compose.yml -f docker-compose.dev.yml up management-console

Set-Location ../IoARRData
docker compose up core gps sensor
```

## Configuration des API

Par défaut, le serveur de développement Vite relaie ces chemins.

```text
/ioarrhost       -> http://127.0.0.1:8000
/ioarriot        -> http://127.0.0.1:8090
/ioarrdata/core  -> http://127.0.0.1:7000
/ioarrdata/gps   -> http://127.0.0.1:7001
/ioarrdata/sensor -> http://127.0.0.1:7002
```

Créez `.env.local` uniquement si les services fonctionnent ailleurs.

```bash
VITE_IOARRHOST_API_URL=/ioarrhost
VITE_IOARRIOT_API_URL=/ioarriot
VITE_IOARRDATA_API_URL=/ioarrdata/core
VITE_IOARRDATA_CORE_API_URL=/ioarrdata/core
VITE_IOARRDATA_GPS_API_URL=/ioarrdata/gps
VITE_IOARRDATA_SENSOR_API_URL=/ioarrdata/sensor

IOARRHOST_PROXY_TARGET=http://127.0.0.1:8000
IOARRIOT_PROXY_TARGET=http://127.0.0.1:8090
IOARRDATA_CORE_PROXY_TARGET=http://127.0.0.1:7000
IOARRDATA_GPS_PROXY_TARGET=http://127.0.0.1:7001
IOARRDATA_SENSOR_PROXY_TARGET=http://127.0.0.1:7002
```

Valeurs par défaut · [`src/config/moduleRegistry.ts`](src/config/moduleRegistry.ts) · [`vite.config.ts`](vite.config.ts)

Les requêtes authentifiées utilisent la session de même origine de l’opérateur. En production, oauth2-proxy et APISIX traduisent la session HttpOnly en jeton Bearer. IoARRHost, IoARRIoT et les trois services IoARRData le valident avant de vérifier les rôles. **Ne placez jamais de jeton dans `VITE_*`.** Vite intègre ces valeurs au code public.

L’authentification Basic de Nginx protège une URL de préproduction sans fournir d’identité OIDC ni de rôles. Sur un VPS limité à Basic, les sondes publiques fonctionnent, mais les applications, jeux de données, métadonnées scientifiques, événements et fonctions IAM renvoient `401`. Configurez [OIDC et oauth2-proxy](../../docs/fr/03-access.md) avant d’autoriser les modifications externes. Ne partagez jamais un jeton administrateur entre navigateurs.

## Fonctions disponibles

### Navigation et appareils

La page d’accueil présente IoARRHost, IoARRIoT et IoARRData. Le menu latéral ouvre des espaces partageables via `#/modules/{module}/{area}`. Le rechargement et les boutons Précédent et Suivant conservent la sélection. Les sondes vérifient les cinq API. L’interface distingue chargement, résultat vide, lecture seule, session expirée et erreur d’API.

IoARRIoT conserve les appareils enregistrés, applique les modifications conditionnelles et demande confirmation avant le retrait. Le serveur gère la pagination bornée et la recherche sur `/ioarriot/api/devices`. Les modifications utilisent des ETag forts de révision.

### Applications, déploiements et routes

Créez des applications dans IoARRHost. La modification des métadonnées et la publication d’une version utilisent l’ETag fort affiché. En cas de `412`, les champs restent remplis jusqu’au rechargement et à la vérification de la révision courante. La publication fige les métadonnées. Le déploiement exige une demande distincte pour une version et un environnement.

Déployer, configurer, redimensionner, démarrer, arrêter, redémarrer ou retirer un déploiement exige un ETag fort et une clé d’idempotence unique par requête. La console distingue l’état souhaité de l’état observé et interroge la file jusqu’à confirmation du résultat par la réconciliation.

Chaque composant affiche son état, ses règles de mise à l’échelle et des extraits de journaux de taille limitée. Configurez les variables non sensibles et les références logiques résolues par le serveur. Le navigateur ne collecte jamais de secret, de chemin de coffre, de nom de Secret Kubernetes ni de jeton Bearer.

Les métadonnées des routes sont en lecture seule. Prévisualisez une route APISIX avec `dry_run` puis confirmez sa publication avec l’ETag fort de l’aperçu dans `If-Match`. Un aperçu modifié ou issu d’un autre module est refusé. Les modules désactivés interdisent les deux actions.

### Jeux de données et observations scientifiques

Dans l’espace IoARRData, le personnel gère les entrées du catalogue IoARRHost et les accès via `/ioarrhost/api/hosting/dataset-principals/`. Il peut créer, modifier et confirmer une suppression. Modification et suppression exigent l’ETag affiché dans `If-Match`. Seuls les superutilisateurs IoARRHost peuvent enregistrer un émetteur et un sujet OIDC. Le formulaire ne demande jamais d’identifiants de connexion, de secret client, de clé API ni de jeton.

Les listes règlent uniquement la visibilité du catalogue IoARRHost. IoARRData contrôle séparément l’accès du personnel ou des administrateurs aux événements à l’échelle du service, indépendamment du jeu de données et de la ligne.

- **Expériences** — Le personnel peut créer, lire, modifier et supprimer des expériences liées à l’UUID d’un projet existant et à une liste validée d’UUID d’objets observés.
- **Capteurs** — Le personnel gère les métadonnées des capteurs génériques et GPS. Toute mesure, position ou association à un objet observé empêche la suppression.
- **GPS / Sensor** — Les 20 observations les plus récentes sont en lecture seule. Avec `summary=true`, l’API omet `payload` et `metadata`.

### Limites et mise en production

Le mode démo simule les métriques et les parcours opérateur. Les API fournissent les états réels, appareils, applications, déploiements, routes, jeux de données, expériences, capteurs, GPS et droits. Les domaines personnalisés, quotas par locataire, cartes, imports et acquisitions en masse, règles de rétention et de routage, traçabilité, preuves d’audit, facturation et assistance attendent des API stables.

Les tests de développement ne suffisent pas pour la production. Respectez les [critères de mise en service](../../docs/production-readiness.md), dont les rôles OIDC, TLS, les secrets externes à la passerelle, les bases persistantes avec sauvegardes, l’audit et les limites de débit.
