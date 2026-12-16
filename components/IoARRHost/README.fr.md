# IoARRHost

[English](README.md) · **Français** · [Deutsch](README.de.md) · [Nederlands](README.nl.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![GitHub Pages](https://img.shields.io/badge/docs-IoARR-006451)](https://smartappli.github.io/IoARR/)

[IoARR](../../README.fr.md) · [Manuel](https://smartappli.github.io/IoARR/fr/) · [TP interactifs](https://smartappli.github.io/IoARR/lab.html#fr/35-release)

Quelle version avez-vous publiée et laquelle est en service ? IoARRHost tient le catalogue des applications de [Smartappli/IoARR](../../README.fr.md) et conserve les métadonnées de chaque version publiée. Il vérifie l’état des services et gère les routes Apache APISIX. Granian exécute l’application Django 6 via ASGI.

La publication d’une version fige les empreintes des images et les profils d’exécution vérifiés. Déployer une version revue sur Kubernetes exige une requête explicite à l’API d’exécution. Un processus de traitement et un contrôleur isolé réconcilient l’opération de façon asynchrone. La construction des images, les domaines personnalisés et les quotas par locataire restent hors périmètre.

## Responsabilités et architecture

Répertoriez les modules activables (`apps.hosting.Module`), synchronisez l’état des applications avec GitHub et publiez les routes APISIX à la demande ou via les webhooks GitHub signés.

```mermaid
flowchart TD
  GitHub["Smartappli/IoARR"] -->|webhook / API| App["Django 6 ASGI + Granian"]
  App --> Hosting["apps.hosting"]
  App --> Gateway["apps.gateway"]
  App --> Valkey["Valkey"]
  Gateway -->|Admin API| APISIX["Apache APISIX"]
  APISIX --> Services["Modules en amont"]
  Hosting --> Queue[("File des opérations")]
  Queue --> Worker["process_runtime_operations"]
  Worker -->|TLS| Controller["runtime-controller"]
  Controller --> Kubernetes
```

| Dossier | Rôle |
| --- | --- |
| [`ioarrhost/settings/`](ioarrhost/settings/) | Paramètres (`base`, `dev`, `prod`, `env`) |
| [`apps/hosting/`](apps/hosting/) | Catalogue et API REST des modules, applications, versions et jeux de données |
| [`apps/gateway/`](apps/gateway/) | Intégration et orchestration GitHub et APISIX |
| [`infra/apisix/`](infra/apisix/) | Exemple de route APISIX autonome |

## Principales routes

### Santé et passerelle

- `GET /api/gateway/health/live/` — processus local, sans dépendance externe.
- `GET /api/gateway/health/ready/` — PostgreSQL + Valkey. `503` si l’un des deux est indisponible.
- `GET /api/gateway/health/` — alias de disponibilité conservé pour compatibilité.
- `POST /api/gateway/github/sync/` — récupère le dernier commit d’un dépôt autorisé. Le nom doit correspondre à la configuration. La branche est passée à GitHub en paramètre de requête.
- `GET /api/gateway/github/repositories/` — dépôts, événements autorisés, modules associés et routes publiques.
- `POST /api/gateway/github/webhook/` — publication signée d’une route. En-têtes obligatoires — `X-Hub-Signature-256`, `X-GitHub-Event`, `X-GitHub-Delivery`. Chaque livraison est traitée au plus une fois en 24 h.

### Prévisualisation et publication des routes APISIX

`POST /api/gateway/apisix/publish/`

1. `dry_run=true` — prévisualisez le contenu sans appeler l’API d’administration APISIX. Le corps et l’en-tête `ETag` contiennent le même ETag fort déterministe.
2. `dry_run=false` — envoyez cet ETag exact dans `If-Match`. APISIX reçoit le contenu qui a passé la comparaison.

| HTTP | Motif |
| --- | --- |
| `428` | Précondition absente |
| `400` | ETag invalide |
| `412` | Contenu modifié depuis l’aperçu |
| `409` · `code=module_disabled` | Module désactivé en base, aperçu compris. Aucun repli sur le manifeste. |
| `400` · `code=module_unknown` | Identifiant absent de la base et des manifestes |
| `409` · `code=module_not_production_ready` | La production exige un manifeste revu avec `production_ready=true` |

Les routes de production reprennent les plugins de supervision. Seuls IoARRHost, IoARRIoT et les trois couches IoARRData reçoivent le jeton OIDC dans `Authorization` et le vérifient par introspection. Les autres cibles suppriment `Authorization` et `X-Forwarded-Access-Token`. Le développement conserve l’en-tête d’autorisation reçu et n’active OpenTelemetry qu’avec un collecteur local.

Avant prévisualisation et publication, IoARRHost refuse les chemins ambigus ou encodés et tout chevauchement exact, parent ou enfant avec une route initiale ou un autre module actif. Seul l’amorçage peut créer ou remplacer ses routes déclarées, même si le slug, le chemin et la cible sont identiques. Les préfixes suivants sont réservés.

`/oauth2` · `/healthz` · `/readyz` · `/apisix` · `/ioarrhost` · `/ioarriot` · `/ioarrdata`

### Catalogue et administration

- `GET/POST /api/hosting/modules/` — gérer les modules hébergés.
- `GET/POST /api/hosting/tools/` — outils associables à plusieurs modules.
- `GET/POST /api/hosting/applications/` — applications multimodules, indépendamment du déploiement.
- `POST /api/hosting/autodiscover/` — découvrir les modules, outils et applications à partir des manifestes.
- `GET /hosting/manage/` — gérer modules, outils, jeux de données visibles, applications et découverte.
- `POST /i18n/setlang/` — changer la langue de l’interface.

### Déploiements Kubernetes

- `GET /api/hosting/runtime-environments/` — environnements autorisés et capacités.
- `GET/POST /api/hosting/deployments/` — états souhaité et observé, création asynchrone. Filtres — `application_id`, `environment`, `observed_state`, `active=true|false`. [IoARRInterface](../IoARRInterface/README.fr.md) parcourt toutes les pages actives pour que les anciennes suppressions ne masquent aucun déploiement administrable.
- `GET/PATCH/DELETE /api/hosting/deployments/{uuid}/` — lire, configurer sous condition ou retirer avec un ETag fort.
- `POST /api/hosting/deployments/{uuid}/actions/` — `start`, `stop`, `restart`, `scale` (selon les capacités de l’environnement).
- `GET /api/hosting/deployments/{uuid}/operations/` · `GET /api/hosting/operations/{uuid}/` — historique persistant. Les opérations actives apparaissent en premier pour permettre la reprise après rechargement.
- `POST /api/hosting/deployments/{uuid}/log-requests/` — un seul extrait temporaire et borné des journaux d’un composant à la fois par déploiement. Actions, configuration et retrait restent possibles.

### Jeux de données et gestion des identités

- `GET/POST /api/hosting/datasets/` — catalogue et listes de visibilité.
- `GET /api/hosting/dataset-principals/` · APISIX `GET /ioarrhost/api/hosting/dataset-principals/` — annuaire réservé au personnel pour modifier les ACL. Il renvoie identifiants, libellés, courriels utiles, états, types d’identité, noms de groupes et un indicateur séparé d’autorisation de provisionnement OIDC. Aucun attribut OIDC, liste de permissions ou jeton.
- `GET/POST /api/iam/users/` — utilisateurs, groupes, permissions et `set-password`.
- `GET/POST /api/iam/oidc-identities/` — lister et créer les identités techniques OIDC pour les ACL, superutilisateurs uniquement.
- `GET/POST /api/iam/groups/` — groupes, rôles et permissions.
- `GET /api/iam/permissions/` — catalogue des permissions Django.
- `GET /iam/manage/` — console de gestion IAM.

## SDK clients pour les outils et applications

Exécutez les exemples depuis `components/IoARRHost`. `YOUR_TOKEN` est une valeur fictive. Utilisez des identifiants locaux et gardez-les hors de Git.

### R · [`sdk/r/ioarrhostR`](sdk/r/ioarrhostR/)

- `ioarrhost_client(base_url, token)`
- `create_tool(...)`, `update_tool(...)`, `list_tools(...)`
- `create_application(...)`, `update_application(...)`, `list_applications(...)`

```r
# install.packages(c("httr2", "jsonlite"))
source("sdk/r/ioarrhostR/R/client.R")

client <- ioarrhost_client("http://localhost:8000", token = "YOUR_TOKEN")

create_tool(
  client,
  name = "Backoffice",
  slug = "backoffice",
  description = "Administration",
  module_ids = c(1, 2),
  enabled = TRUE
)

create_application(
  client,
  name = "Storefront",
  slug = "storefront",
  description = "E-commerce",
  module_ids = c(1),
  enabled = TRUE
)
```

### Python · [`sdk/python`](sdk/python/)

```python
from ioarrhost_sdk import IoARRHostClient

client = IoARRHostClient("http://localhost:8000", token="YOUR_TOKEN")

client.create_tool(
    name="Backoffice",
    slug="backoffice",
    description="Administration",
    module_ids=[1, 2],
    enabled=True,
)

client.create_application(
    name="Storefront",
    slug="storefront",
    description="E-commerce",
    module_ids=[1],
    enabled=True,
)
```

### Rust · [`sdk/rust/ioarrhost-sdk`](sdk/rust/ioarrhost-sdk/)

```rust
use ioarrhost_sdk::IoARRHostClient;

fn demo() -> Result<(), reqwest::Error> {
    let client = IoARRHostClient::new("http://localhost:8000", Some("YOUR_TOKEN".to_string()));

    client.create_tool("Backoffice", "backoffice", "Administration", vec![1, 2], true)?;
    client.create_application("Storefront", "storefront", "E-commerce", vec![1], true)?;
    Ok(())
}
```

### Go · [`sdk/go/ioarrhost-sdk`](sdk/go/ioarrhost-sdk/)

```go
package main

import (
    "fmt"

    ioarrhostsdk "github.com/Smartappli/IoARR/components/IoARRHost/sdk/go/ioarrhost-sdk"
)

func main() {
    client := ioarrhostsdk.NewClient("http://localhost:8000", "YOUR_TOKEN")
    resp, err := client.CreateTool("Backoffice", "backoffice", "Administration", []int{1, 2}, true)
    if err != nil {
        panic(err)
    }
    fmt.Println(string(resp))
}
```

### Julia · [`sdk/julia/IoARRHostSDK.jl`](sdk/julia/IoARRHostSDK.jl/)

```julia
using IoARRHostSDK

client = IoARRHostClient("http://localhost:8000"; token="YOUR_TOKEN")
create_tool(client; name="Backoffice", slug="backoffice", description="Administration", module_ids=[1, 2], enabled=true)
```

### Java · [`sdk/java/ioarrhost-sdk`](sdk/java/ioarrhost-sdk/)

```java
import io.ioarrhost.sdk.IoARRHostClient;
import java.util.List;

IoARRHostClient client = new IoARRHostClient("http://localhost:8000", "YOUR_TOKEN");
String response = client.createTool("Backoffice", "backoffice", "Administration", List.of(1, 2), true);
System.out.println(response);
```

## Manifestes d’hébergement et de passerelle

| Source | Obligatoires | Facultatifs |
| --- | --- | --- |
| `manifests/modules/*.json` | `name`, `slug`, `image` | `branch`, `repository_owner`, `repository_name`, `source_path`, `deployment_target`, `public_path`, `upstream_host`, `upstream_port`, `healthcheck_path`, `contract_topics`, `production_ready`, `enabled` |
| `manifests/tools/*.json`, `manifests/applications/*.json` | `name`, `slug` | `description`, `enabled`, `module_slugs`, `version` (SemVer), `version_notes` |

Manifestes des dépôts ([`manifests/repositories/*.json`](manifests/repositories/))

- `repository_full_name`, `allowed_events`
- `source_dependency` (`type`, `repository_full_name`, `versioning`, `version`, `ref`, `commit_sha`)
- `path_mappings` (`prefix`, `module_slug`)
- `route_defaults` (`module_slug`, `public_path`, `upstream_host`, `upstream_port`)

La découverte crée ou met à jour `Module`, `Tool` et `HostedApplication`, synchronise les liens et enregistre une version immuable si `version` est fourni. La révision change seulement si les métadonnées, les liens ou la version courante changent. Un rejeu identique est sans effet. Réutiliser un numéro avec des notes différentes annule toute la découverte.

Les manifestes des dépôts associent les webhooks GitHub aux modules et définissent les routes APISIX par défaut sans créer d’enregistrement en base. Chaque `source_path` de `Smartappli/IoARR` doit correspondre à une entrée de `path_mappings`.

### Langues de l’interface de gestion

`/hosting/manage/` — Le sélecteur propose l’arabe, le chinois simplifié, l’anglais, le français, le russe et l’espagnol.

[`locale/<lang>/LC_MESSAGES/django.po`](locale/)

## Versions des outils et des applications

`Tool` / `HostedApplication` — version courante (`current_version`), date de publication (`released_at`), historique (`versions`). Filtre — `?current_version=<semver>`.

- `GET /api/hosting/tools/{id}/versions/`
- `POST /api/hosting/tools/{id}/versions/` — `{ "version": "1.2.3", "notes": "...", "source": "manual" }`
- `GET /api/hosting/applications/{id}/versions/`
- `POST /api/hosting/applications/{id}/versions/` — `If-Match` (ETag fort courant de l’application).

| HTTP | Résultat de la publication |
| --- | --- |
| `201` | Nouvelle version. Seule la publication peut faire avancer les deux champs en lecture seule du catalogue. |
| `200` | Même numéro, `notes` et `source`. Renvoie la version existante sans modifier les dates, avancer la révision, émettre d’événement ni rétablir une ancienne version courante. |
| `409` · `code=version_conflict` | Métadonnées différentes pour le même numéro. Aucun changement. |

L’historique, l’instantané d’exécution protégé par empreinte, le pointeur du catalogue et l’incrément de `HostedApplication.revision` sont enregistrés atomiquement. Le même verrou de ligne protège `If-Match`. Tout succès renvoie l’ETag courant, y compris le rejeu exact avec la révision courante. Une version est déployable uniquement si toutes les images et tous les profils le sont.

## Exécution sur Kubernetes

L’API d’exécution renvoie `503` tant que `IOARRHOST_RUNTIME_ENABLED=true` n’est pas défini. Le serveur web valide les profils et enregistre durablement les opérations sans identifiants Kubernetes. Un processus distinct réserve une opération en file et appelle le contrôleur interne en TLS avec un jeton Bearer. Choisissez le mode continu ou une exécution unique.

```bash
python manage.py process_runtime_operations
python manage.py process_runtime_operations --once
```

| Route du processus | Vérification |
| --- | --- |
| `/health/ready` | Boucle de traitement récente et base de la file accessible |
| `/health/live` | Échec après deux délais de battement pour permettre à Kubernetes de relancer un processus bloqué |
| `/metrics` | Taille et âge de la file par état, types d’opération, baux expirés et erreurs actives du contrôleur |

Le processus dispose d’une interface dédiée. Les étiquettes excluent les identifiants d’application, de déploiement et d’idempotence. Le contrôleur expose aussi `/metrics` en TLS pour contrôler l’accès Kubernetes. La NetworkPolicy réserve cet accès à Prometheus.

### Cycle de vie d’une opération

Chaque modification exige une `Idempotency-Key` de 8 à 128 caractères autorisés. Utilisez l’ETag de `HostedApplication` pour la création et celui du déploiement pour la configuration, les actions, les demandes de journaux et la suppression. `202` indique la mise en file. Consultez l’opération pour le résultat final.

Chaque module enregistré lors de la publication doit satisfaire ces conditions.

1. Module activé, cible Kubernetes et slug compatible avec l’environnement d’exécution.
2. Image immuable autorisée par la politique de l’environnement (`repository@sha256:<64 hex>`).
3. Profil activé et vérifié dont l’empreinte correspond exactement au port, à la sonde, aux ressources, aux clés de configuration et aux règles réseau.

L’environnement limite chaque extrait de journaux. Le cache l’efface après cinq minutes. La réponse porte `Cache-Control: private, no-store`. Les domaines personnalisés exigent une transaction commune pour DNS, certificats et rappels OIDC. Le contrôleur refuse les domaines et les FQDN dans `network_egress` tant que le réseau ne peut appliquer ces règles.

Après retrait, le contrôleur efface sa ConfigMap d’état une fois les Deployments, Services, HPA et ConfigMaps des composants supprimés. Un rejeu de `DELETE` sans état recrée seulement l’état temporaire nécessaire au nettoyage. L’admission d’un déploiement récupère les anciennes entrées `phase=deleted` pour préserver le quota de l’espace de noms.

### Paramètres du contrôleur et du processus

```bash
IOARRHOST_RUNTIME_ENABLED=true
IOARRHOST_RUNTIME_CONTROLLER_URL=https://runtime-controller.internal
IOARRHOST_RUNTIME_CONTROLLER_TOKEN=<secret>
IOARRHOST_RUNTIME_CONTROLLER_TIMEOUT_SECONDS=15
IOARRHOST_RUNTIME_CONTROLLER_CA_FILE=/var/run/runtime-controller-ca/ca.crt
IOARRHOST_RUNTIME_WORKER_METRICS_BIND=127.0.0.1
IOARRHOST_RUNTIME_WORKER_METRICS_PORT=9102
IOARRHOST_RUNTIME_WORKER_HEARTBEAT_TIMEOUT_SECONDS=90
```

En production, seul le drapeau d’activation est partagé avec le serveur web. Le processus de traitement monte le jeton du contrôleur et le faisceau de certificats. Seul le pod du contrôleur possède les droits Kubernetes dans l’espace applicatif isolé.

Un `Lease` Kubernetes sérialise `deploy`, `action` et `undeploy` par déploiement. Le contrôleur renouvelle le bail pendant les changements, ne reprend un verrou abandonné qu’après expiration et le libère sous préconditions Kubernetes. L’état et les journaux se lisent sans verrou.

- `RUNTIME_CONTROLLER_LEASE_DURATION_SECONDS` — 30 s
- `RUNTIME_CONTROLLER_LEASE_ACQUIRE_TIMEOUT_SECONDS` — 10 s → `429 runtime_busy` (nouvelle tentative du processus)

### Références aux secrets

Les valeurs sensibles sont interdites dans `configuration`. Seuls les noms canoniques de `RuntimeEnvironment.policy.allowed_secret_refs` sont acceptés dans `secret_refs`. Le contrôleur résout chacun en `<RUNTIME_CONTROLLER_SECRET_NAME_PREFIX>-<name>`. N’incluez jamais `ioarrapp-` dans une référence.

Le contrôleur ne peut pas lire les Secrets. Il peut seulement effectuer `get` sur la ConfigMap opérateur `ioarrhost-runtime-secret-catalog` dans un autre espace de noms. Avant toute modification, chaque entrée JSON doit indiquer le nom résolu et les clés d’environnement autorisées, sans valeur secrète. Un catalogue vide ou une entrée absente ou incohérente bloque le changement. Kubernetes signale les Secrets ou clés manquants au déploiement sans exposer leur valeur.

Créez les Secrets réels, remplacez le catalogue immuable puis synchronisez les mêmes noms logiques dans l’environnement.

```bash
python manage.py provision_runtime_environment \
  --allowed-secret-ref database \
  --allowed-secret-ref shared-api
```

- Sans option — créer une liste vide au premier lancement ou conserver la liste existante.
- `--allowed-secret-ref` — remplacer toute la liste.
- `--clear-allowed-secret-refs` — vider explicitement la liste.

## Gestion des outils et des applications

### Filtres des modules

- `?enabled=true|false`
- `?repository=Smartappli/IoARR` · `?repository=IoARR`
- `?repository_owner=Smartappli` · `?repository_name=IoARR`
- `?deployment_target=compose|kubernetes|swarm|external`
- `?has_public_route=true|false`

### Filtres des outils et applications

- `?enabled=true|false`
- `?module_slug=<slug>`
- `?search=<text>` — nom, slug, description, slug du module

### Associations de modules

- `POST /api/hosting/tools/{id}/attach-module/` → `{ "module_id": <id> }`
- `POST /api/hosting/tools/{id}/detach-module/` → `{ "module_id": <id> }`
- `GET /api/hosting/tools/{id}/modules/`
- `POST /api/hosting/applications/{id}/attach-module/` → `{ "module_id": <id> }`
- `POST /api/hosting/applications/{id}/detach-module/` → `{ "module_id": <id> }`
- `GET /api/hosting/applications/{id}/modules/`

Chaque `HostedApplication` expose une `revision` positive en lecture seule et un ETag fort tel que `"3"` dans le détail. Envoyez cette valeur exacte dans `If-Match` pour toute modification, publication ou association. Un changement effectif incrémente la révision et tente de notifier Core NATS si activé. Répéter une association ou dissociation déjà réalisée reste sans effet.

`PATCH` · `PUT` · `DELETE` · `attach-module` · `detach-module` · publication

- `428` — en-tête absent
- `400` — ETag faible ou mal formé
- `412` — révision périmée, ETag courant renvoyé

## Démarrage local

Depuis `components/IoARRHost`, copiez le modèle si nécessaire, remplacez les valeurs fictives et démarrez Compose.

```bash
test -f .env || cp .env.example .env
```

```bash
docker compose up
```

- Granian ASGI — [http://localhost:8000](http://localhost:8000). Le démarrage exécute `migrate` + `collectstatic`.
- SQLite — `IOARRHOST_DB_PATH` (`/data/db.sqlite3`).
- `valkey` — contrôle de santé et volume persistant.
- APISIX attend que l’API Django soit opérationnelle avant d’exposer les routes.

## Sécurité et production

- Remplacez toutes les valeurs fictives, dont `replace-me`. N’exposez qu’APISIX en périphérie.
- `DJANGO_ALLOWED_HOSTS` — une valeur vide ou `*` empêche le démarrage.
- `IOARRHOST_API_TOKENS` — lecture par compte de service. `IOARRHOST_ADMIN_API_TOKENS` — administration.
- OIDC — `IOARRHOST_OIDC_INTROSPECTION_URL`, `IOARRHOST_OIDC_ISSUER`, `IOARRHOST_OIDC_AUDIENCE`, `IOARRHOST_OIDC_READ_GROUPS`, `IOARRHOST_OIDC_ADMIN_GROUPS` et identifiants confidentiels du client.

L’introspection vérifie l’activité du jeton, l’émetteur, l’audience et l’appartenance au groupe avant authentification. Seul l’attribut de premier niveau nommé par `IOARRHOST_OIDC_GROUPS_CLAIM` (par défaut `groups`) donne les droits du groupe. Les attributs suivants n’accordent aucun privilège. Les ACL directes persistantes nécessitent un provisionnement distinct.

`scope` · `scp` · `roles` · `realm_access.roles`

### APISIX

- `APISIX_ROUTE_ALLOWED_UPSTREAM_HOSTS` et/ou `APISIX_ROUTE_ALLOWED_UPSTREAM_SUFFIXES`
- `APISIX_ROUTE_ALLOWED_UPSTREAM_PORTS`
- `APISIX_ROUTE_ALLOWED_UPSTREAMS` — couples exacts `host:port`

Exigez un nom DNS dans un domaine autorisé, un port permis et un couple explicite pour éviter de croiser les entrées. Les adresses IP, `localhost` et les métacaractères sont refusés. Sans politique explicite, la publication dynamique est bloquée en production. En développement, les valeurs viennent des manifestes et de `APISIX_UPSTREAM_HOST`. `APISIX_ROUTE_RESERVED_PATH_PREFIXES` complète les préfixes réservés intégrés.

**`409` · `code=route_revocation_unavailable`**

IoARRHost considère tout `Module` doté d’un triplet de routage complet comme potentiellement publié. Il bloque sa désactivation, sa suppression, son renommage et la modification du chemin ou de la cible. Les autres métadonnées restent modifiables. Un module sans route publique peut être supprimé. Un retrait externe ne lève pas le blocage. Le retrait exige un `DELETE` APISIX autorisé avec précondition et trace d’audit durable. Une intervention directe via l’API d’administration contourne ces garanties et relève d’une procédure distincte.

### Webhooks, base de données et dépendances

- GitHub — `GITHUB_WEBHOOK_SECRET`, `GITHUB_ALLOWED_REPOSITORIES=Smartappli/IoARR`, `X-GitHub-Delivery` (déduplication sur 24 h).
- La production exige PostgreSQL et refuse SQLite — `IOARRHOST_DATABASE_SSLMODE=verify-full`, `IOARRHOST_DATABASE_SSLROOTCERT`.
- L’image installe `requirements.lock` avec `--require-hashes`. Après mise à jour des dépendances, régénérez le fichier depuis `uv.lock`.

```bash
uv export --frozen --no-dev --no-emit-project --format requirements.txt --output-file requirements.lock
```

## ASGI, cache et sessions

- ASGI uniquement, sans point d’entrée WSGI — `ioarrhost.asgi:application`.
- `granian --interface asgi ioarrhost.asgi:application`
- `SESSION_ENGINE=django.contrib.sessions.backends.cached_db` — persistance en base et cache Valkey.
- `CACHES["default"]` → `VALKEY_URL`. Développement isolé uniquement — `redis://valkey:6379/1`. La production exige TLS (`rediss://<host>:6380/1`).
- Fichiers statiques — `ServeStatic` + `CompressedManifestStaticFilesStorage`.

## Messagerie interne (NATS)

| Variable | Valeur par défaut |
| --- | --- |
| `NATS_URL` | `nats://nats:4222` |
| `NATS_STREAM` | `ioarrhost` |
| `NATS_SUBJECT_PREFIX` | `ioarrhost` |
| `NATS_ENABLED` | `false` |

Sujets des événements entre services

- `ioarrhost.hosting.module.created`
- `ioarrhost.hosting.tool.version-released`
- `ioarrhost.gateway.route.publish.requested`

Consommateur — `python -m apps.common.events.worker`.

## Workflows GitHub

Le monorepo exécute [Component CI](../../.github/workflows/components.yml). Les définitions suivantes du dossier `.github/workflows/` du composant décrivent ses contrôles autonomes.

- [CI Django IoARRHost](.github/workflows/ci.yml) — Linux, macOS, Windows · Python 3.12–3.14 · contrôles des migrations, tests, couverture et compilation (`coverage.xml`).
- [SonarCloud](.github/workflows/sonarcloud.yml) — Ubuntu, Python 3.14, `SonarSource/sonarqube-scan-action`, [`sonar-project.properties`](sonar-project.properties).
- [Validate APISIX Routes](.github/workflows/apisix-routes-validate.yml) — valider le JSON et les routes principales, IoARRIoT et IoARRData.
- [Validate Hosting Manifests](.github/workflows/hosting-manifests-validate.yml) — vérifier la cohérence des manifestes, routes APISIX, analyses Renovate et tags stricts pour `production_ready=true`.
- [Pre-commit](.github/workflows/pre-commit.yml) — `uv run pre-commit run --all-files --show-diff-on-failure` (Ruff `--select ALL`, `ruff-format`).

Ces commandes s’exécutent sur une machine isolée dédiée à l’intégration continue. L’option `--system` installe les paquets dans l’environnement Python de cette machine.

```bash
uv pip install --system -r requirements.txt
uv pip install --system -e .
uv pip install --system coverage
uv run python manage.py makemigrations --check --dry-run
DJANGO_SETTINGS_MODULE=ioarrhost.settings.test uv run coverage run manage.py test tests --verbosity 2
uv run coverage report --fail-under=80
uv run coverage xml -o coverage.xml
```

### Automatisation des dépendances

- [Dependabot](.github/dependabot.yml) — chaque semaine (Python, Rust, Go, Docker Compose, GitHub Actions). `runtime-risk` — pip à la racine, Compose et Actions.
- [Renovate](.github/workflows/renovate.yml) — des expressions régulières repèrent les images Docker dans `manifests/modules/*.json` (`smartappli-ghcr`, `public-image`). Approuvez les versions majeures dans le Dependency Dashboard. Préférez `secrets.RENOVATE_TOKEN` au jeton de repli `github.token` pour les permissions et déclenchements.
- [`manifests/repositories/ioarr.json`](manifests/repositories/ioarr.json) — épingle la source par SHA de commit Git.
- Les tags implicites, `latest` et `local-placeholder` exigent `production_ready=false`. En production, utilisez un tag de version explicite ou une empreinte.

## Visibilité des jeux de données

Connectez-vous à `/hosting/manage/`. Les entrées doivent être actives (`enabled=true`) et attribuées directement (`dataset.users`) ou par groupe (`dataset.groups`). Les superutilisateurs voient toutes les entrées actives. L’API applique les mêmes restrictions aux comptes hors personnel. Le personnel voit toutes les entrées et peut modifier le catalogue.

- Filtres — `enabled`, `module_slug`, `search`, `ordering`.
- Personnel uniquement — `user_id`, `group_id`, ACL `user_ids`, `group_ids`.
- L’écriture exige le statut staff ou un jeton administrateur équivalent.

Ces listes règlent uniquement la visibilité du catalogue. [IoARRData](../IoARRData/README.fr.md) contrôle son propre groupe administrateur pour les événements GPS et Sensor à l’échelle du service, indépendamment des jeux de données, objets observés et lignes.

### Créer une identité OIDC stable

Les ACL directes utilisent une clé locale stable dérivée de `issuer + sub`. Le champ modifiable `preferred_username` est ignoré. L’attribut `groups` peut correspondre aux groupes Django existants. Un jeton de service statique conserve son `username` technique et ne voit aucune entrée sans identité ou groupe local correspondant.

Après `python manage.py migrate`, un superutilisateur ou un jeton de `IOARRHOST_ADMIN_API_TOKENS` peut envoyer cette requête sans secret.

`POST /api/iam/oidc-identities/`

```json
{
  "issuer": "https://identity.example.com/realms/ioarr",
  "subject": "248289761001",
  "display_name": "Ada Operator",
  "email": "ada@example.com"
}
```

Le champ `issuer` doit correspondre exactement à `IOARRHOST_OIDC_ISSUER`. Utilisez HTTPS canonique avec schéma et hôte en minuscules, sans identifiants, paramètres, fragment, segments point ou double point ni port 443 explicite. Une configuration absente, invalide ou différente renvoie `400`. Fournissez un sujet non vide sans espaces autour.

L’API calcule `oidc:<sha256(issuer + NUL + sub)>` et relie la clé à un `User` technique Django sans droit staff, statut de superutilisateur ni mot de passe utilisable. Elle refuse les champs supplémentaires, y compris la clé calculée, les mots de passe et les jetons OIDC.

- `201` — `created=true`, `user_id`, `acl_username`.
- `200` — `created=false`. Seuls `display_name` et `email` peuvent changer. Vérifiez `metadata_updated`.
- `409` — clé locale occupée ou liaison incohérente.
- `GET /api/iam/oidc-identities/` — identités et libellés lisibles (`Cache-Control: no-store`).

Ajoutez le `user_id` reçu à `user_ids` dans un `PATCH` du jeu de données avec l’ETag courant dans `If-Match`. `GET /api/iam/users/` inclut un champ `oidc_identity` lisible et nullable. L’API utilisateur renvoie `409` en cas de changement de nom ou de privilèges, d’attribution d’un mot de passe ou de suppression du compte technique.

`oidc_identity` → `display_name`, `email`, `issuer`, `subject`, `label`.

### Supprimer une identité OIDC

`DELETE /api/iam/oidc-identities/{id}/` · `Cache-Control: no-store`

Seuls les superutilisateurs peuvent appeler cette route. Envoyez une requête sans corps. L’API verrouille l’identité et le compte. Une ACL directe, un groupe, une permission ou une liaison non conforme au compte attendu sans mot de passe ni privilèges bloque la suppression avec `409`. Sinon les deux enregistrements sont supprimés atomiquement (`204`). Un rejeu renvoie `404`.

`iam.oidc_acl_identity.deprovisioned` — identifiants locaux, clé ACL opaque et acteur uniquement. Ne transmettez jamais le `subject` brut.

### Révisions et audit des jeux de données

Le détail expose `revision`, `updated_at` et un ETag fort. Transmettez-le dans `If-Match` pour `PATCH`, `PUT` et `DELETE`. IoARRInterface demande confirmation avant suppression. Un ETag absent, invalide ou périmé renvoie respectivement `428`, `400` ou `412`. En cas de conflit, la réponse fournit l’ETag et la révision courants. Seule la correspondance exacte supprime l’entrée (`204`).

Avec Core NATS, les créations, modifications et suppressions tentent d’émettre `hosting.dataset.*` avec acteur et révision. La configuration Kubernetes de base fixe `NATS_ENABLED=false`. Ces notifications de développement ne disposent ni de file d’envoi transactionnelle ni d’acquittement durable. La [mise en production](../../docs/production-readiness.md) exige un journal d’audit persistant corrélé à l’acteur et à la requête, avec preuve de reprise.
