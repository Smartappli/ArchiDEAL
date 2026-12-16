# IoARRHost

[English](README.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Nederlands** · [Español](README.es.md) · [Português](README.pt.md)

[![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![GitHub Pages](https://img.shields.io/badge/docs-IoARR-006451)](https://smartappli.github.io/IoARR/)

[IoARR](../../README.nl.md) · [Handleiding](https://smartappli.github.io/IoARR/nl/) · [Interactieve practica](https://smartappli.github.io/IoARR/lab.html#nl/35-release)

Welke versie hebt u gepubliceerd en welke draait er nu? IoARRHost beheert de toepassingencatalogus van [Smartappli/IoARR](../../README.nl.md) en bewaart de metadata van elke gepubliceerde versie. De dienst controleert de status van de toepassingen en beheert de routes in Apache APISIX. Granian draait de Django 6-toepassing via ASGI.

Publicatie legt de hashes van images en de gecontroleerde uitvoeringsprofielen vast. Voor de implementatie van een beoordeelde versie in Kubernetes is een afzonderlijk verzoek aan de runtime-API nodig. Een worker en een geïsoleerde controller stemmen de toestand asynchroon af. Images bouwen, eigen domeinen en tenantquota vallen buiten deze dienst.

## Taken en architectuur

Registreer modules die beheerders kunnen inschakelen (`apps.hosting.Module`), synchroniseer de applicatiestatus met GitHub en publiceer APISIX-routes op verzoek of via ondertekende GitHub-webhooks.

```mermaid
flowchart TD
  GitHub["Smartappli/IoARR"] -->|webhook / API| App["Django 6 ASGI + Granian"]
  App --> Hosting["apps.hosting"]
  App --> Gateway["apps.gateway"]
  App --> Valkey["Valkey"]
  Gateway -->|Admin API| APISIX["Apache APISIX"]
  APISIX --> Services["Achterliggende diensten"]
  Hosting --> Queue[("Wachtrij")]
  Queue --> Worker["process_runtime_operations"]
  Worker -->|TLS| Controller["runtime-controller"]
  Controller --> Kubernetes
```

| Map | Doel |
| --- | --- |
| [`ioarrhost/settings/`](ioarrhost/settings/) | Instellingen (`base`, `dev`, `prod`, `env`) |
| [`apps/hosting/`](apps/hosting/) | Catalogus en REST-API voor modules, applicaties, versies en datasets |
| [`apps/gateway/`](apps/gateway/) | Integratie en orkestratie van GitHub en APISIX |
| [`infra/apisix/`](infra/apisix/) | Voorbeeldroute voor zelfstandig APISIX |

## Belangrijkste eindpunten

### Status en gateway

- `GET /api/gateway/health/live/` — alleen het lokale proces, zonder externe afhankelijkheden.
- `GET /api/gateway/health/ready/` — PostgreSQL + Valkey. `503` als een van beide onbereikbaar is.
- `GET /api/gateway/health/` — compatibiliteitsalias voor de gereedheidscontrole.
- `POST /api/gateway/github/sync/` — haal de laatste commit van een toegestane repository op. De naam moet overeenkomen met de configuratie. GitHub ontvangt de branch als queryparameter.
- `GET /api/gateway/github/repositories/` — repository’s, toegestane gebeurtenissen, gekoppelde modules en openbare routes.
- `POST /api/gateway/github/webhook/` — ondertekende routepublicatie. Vereiste headers — `X-Hub-Signature-256`, `X-GitHub-Event`, `X-GitHub-Delivery`. Elke levering wordt binnen 24 uur hoogstens één keer verwerkt.

### APISIX-routes bekijken en publiceren

`POST /api/gateway/apisix/publish/`

1. `dry_run=true` — bekijk de inhoud zonder de APISIX-beheer-API aan te roepen. Het antwoord en de header `ETag` bevatten dezelfde deterministische sterke ETag.
2. `dry_run=false` — stuur precies die ETag in `If-Match`. APISIX ontvangt de gecontroleerde inhoud.

| HTTP | Reden |
| --- | --- |
| `428` | Ontbrekende voorwaarde |
| `400` | Ongeldige ETag |
| `412` | Inhoud gewijzigd sinds het voorbeeld |
| `409` · `code=module_disabled` | Module uitgeschakeld in de database. Ook het voorbeeld is geblokkeerd. Geen terugval op het manifest. |
| `400` · `code=module_unknown` | Slug ontbreekt in database en manifesten |
| `409` · `code=module_not_production_ready` | Productie vereist een gecontroleerd manifest met `production_ready=true` |

Productieroutes nemen de monitoringplugins over. Alleen IoARRHost, IoARRIoT en de drie IoARRData-lagen ontvangen het OIDC-token in `Authorization` en controleren het via introspectie. Andere doelen verwijderen `Authorization` en `X-Forwarded-Access-Token`. De ontwikkelomgeving behoudt de inkomende autorisatieheader en activeert OpenTelemetry alleen met een lokale collector.

Vóór voorvertoning en publicatie weigert IoARRHost dubbelzinnige of gecodeerde paden en gelijke, bovenliggende of onderliggende paden van initiële routes of andere actieve modules. Alleen het initialisatieproces mag zijn routes aanmaken of vervangen, ook bij identieke slug, pad en bestemming. De volgende prefixen zijn gereserveerd.

`/oauth2` · `/healthz` · `/readyz` · `/apisix` · `/ioarrhost` · `/ioarriot` · `/ioarrdata`

### Catalogus en beheer

- `GET/POST /api/hosting/modules/` — gehoste modules beheren.
- `GET/POST /api/hosting/tools/` — hulpmiddelen met koppelingen naar meerdere modules.
- `GET/POST /api/hosting/applications/` — applicaties met meerdere modules, los van implementatie.
- `POST /api/hosting/autodiscover/` — modules, hulpmiddelen en applicaties uit manifesten inlezen.
- `GET /hosting/manage/` — modules, hulpmiddelen, zichtbare datasets, applicaties en detectie beheren.
- `POST /i18n/setlang/` — interfacetaal wijzigen.

### Kubernetes-implementaties

- `GET /api/hosting/runtime-environments/` — toegestane omgevingen en mogelijkheden.
- `GET/POST /api/hosting/deployments/` — gewenste en waargenomen toestand, asynchroon aanmaken. Filters — `application_id`, `environment`, `observed_state`, `active=true|false`. [IoARRInterface](../IoARRInterface/README.nl.md) leest alle actieve pagina’s zodat verwijderde items geen beheerbare implementaties verbergen.
- `GET/PATCH/DELETE /api/hosting/deployments/{uuid}/` — lezen, voorwaardelijk configureren of verwijderen met een sterke ETag.
- `POST /api/hosting/deployments/{uuid}/actions/` — `start`, `stop`, `restart`, `scale` (afhankelijk van de omgeving).
- `GET /api/hosting/deployments/{uuid}/operations/` · `GET /api/hosting/operations/{uuid}/` — blijvende geschiedenis. Actieve bewerkingen staan vooraan zodat je ze na vernieuwen kunt hervatten.
- `POST /api/hosting/deployments/{uuid}/log-requests/` — per implementatie één tijdelijk, begrensd logfragment van een component tegelijk. Acties, configuratie en verwijdering blijven mogelijk.

### Datasets en identiteitsbeheer

- `GET/POST /api/hosting/datasets/` — catalogus en zichtbaarheidslijsten.
- `GET /api/hosting/dataset-principals/` · APISIX `GET /ioarrhost/api/hosting/dataset-principals/` — lijst voor personeel dat ACL’s bewerkt. Bevat ID’s, labels, relevante e-mailadressen, status, identiteitstypes, groepsnamen en een aparte aanduiding voor OIDC-toewijzing. Geen claims, rechtenlijsten of tokens.
- `GET/POST /api/iam/users/` — gebruikers, groepen, rechten en `set-password`.
- `GET/POST /api/iam/oidc-identities/` — technische OIDC-identiteiten voor ACL’s tonen en aanmaken, alleen voor supergebruikers.
- `GET/POST /api/iam/groups/` — groepen, rollen en rechten.
- `GET /api/iam/permissions/` — overzicht van Django-rechten.
- `GET /iam/manage/` — IAM-beheerconsole.

## Client-SDK’s voor hulpmiddelen en applicaties

Voer de voorbeelden uit in `components/IoARRHost`. `YOUR_TOKEN` is een voorbeeldwaarde. Houd lokale toegangsgegevens buiten Git.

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

## Manifesten voor hosting en gateway

| Bron | Verplicht | Optioneel |
| --- | --- | --- |
| `manifests/modules/*.json` | `name`, `slug`, `image` | `branch`, `repository_owner`, `repository_name`, `source_path`, `deployment_target`, `public_path`, `upstream_host`, `upstream_port`, `healthcheck_path`, `contract_topics`, `production_ready`, `enabled` |
| `manifests/tools/*.json`, `manifests/applications/*.json` | `name`, `slug` | `description`, `enabled`, `module_slugs`, `version` (SemVer), `version_notes` |

Repositorymanifesten ([`manifests/repositories/*.json`](manifests/repositories/))

- `repository_full_name`, `allowed_events`
- `source_dependency` (`type`, `repository_full_name`, `versioning`, `version`, `ref`, `commit_sha`)
- `path_mappings` (`prefix`, `module_slug`)
- `route_defaults` (`module_slug`, `public_path`, `upstream_host`, `upstream_port`)

Detectie maakt `Module`, `Tool` en `HostedApplication` aan of werkt ze bij, synchroniseert koppelingen en legt een onveranderlijke versie vast als `version` is ingevuld. Alleen gewijzigde metadata, koppelingen of de huidige versie verhogen de revisie. Identieke invoer verandert niets. Afwijkende notities bij hetzelfde nummer draaien de detectie terug.

Repositorymanifesten koppelen GitHub-webhooks aan modules en definiëren standaardroutes voor APISIX zonder database-items aan te maken. Elke `source_path` in `Smartappli/IoARR` vereist een overeenkomstige vermelding in `path_mappings`.

### Talen van de beheerinterface

`/hosting/manage/` — De taalkiezer biedt Arabisch, vereenvoudigd Chinees, Engels, Frans, Russisch en Spaans.

[`locale/<lang>/LC_MESSAGES/django.po`](locale/)

## Versies van hulpmiddelen en applicaties

`Tool` / `HostedApplication` — huidige versie (`current_version`), publicatiedatum (`released_at`), geschiedenis (`versions`). Filter — `?current_version=<semver>`.

- `GET /api/hosting/tools/{id}/versions/`
- `POST /api/hosting/tools/{id}/versions/` — `{ "version": "1.2.3", "notes": "...", "source": "manual" }`
- `GET /api/hosting/applications/{id}/versions/`
- `POST /api/hosting/applications/{id}/versions/` — `If-Match` (huidige sterke ETag van de applicatie).

| HTTP | Publicatieresultaat |
| --- | --- |
| `201` | Nieuwe versie. Alleen publicatie werkt de twee alleen-lezenvelden van de catalogus bij. |
| `200` | Gelijk nummer, `notes` en `source`. Geeft de bestaande versie terug zonder datums, revisie of catalogusverwijzing te wijzigen of een gebeurtenis te verzenden. |
| `409` · `code=version_conflict` | Andere metadata bij hetzelfde nummer. Geen wijzigingen. |

De geschiedenis, de met een hash beveiligde momentopname, de catalogusverwijzing en de verhoging van `HostedApplication.revision` worden atomair opgeslagen. Dezelfde rijvergrendeling beschermt `If-Match`. Elk geslaagd antwoord bevat de huidige ETag, ook bij identieke herhaling met de huidige revisie. Alle images en profielen moeten geschikt zijn voor implementatie.

## Kubernetes-runtime

De runtime-API geeft `503` terug totdat `IOARRHOST_RUNTIME_ENABLED=true` is ingesteld. De webserver controleert profielen en bewaart bewerkingen duurzaam zonder Kubernetes-inloggegevens. Een aparte worker reserveert een taak uit de wachtrij en roept de interne controller aan via TLS met een bearertoken. Kies voor continu of eenmalig uitvoeren.

```bash
python manage.py process_runtime_operations
python manage.py process_runtime_operations --once
```

| Workereindpunt | Controle |
| --- | --- |
| `/health/ready` | Recente verwerkingscyclus en toegang tot de wachtrijdatabase |
| `/health/live` | Mislukt na twee heartbeattermijnen zodat Kubernetes een vastgelopen worker kan herstarten |
| `/metrics` | Wachtrijlengte en leeftijd per status, bewerkingstypen, verlopen leases en actieve controllerfouten |

De worker gebruikt een eigen luisteradres. Labels bevatten geen applicatie-, implementatie- of idempotentie-ID’s. De controller controleert de toegang tot Kubernetes ook via `/metrics` over TLS. De NetworkPolicy laat alleen Prometheus toe.

### Levenscyclus van een bewerking

Elke wijziging vereist een `Idempotency-Key` van 8 tot 128 toegestane tekens. Gebruik bij aanmaak de ETag van `HostedApplication` en voor configuratie, acties, logaanvragen en verwijdering die van de implementatie. `202` betekent in de wachtrij. Raadpleeg de bewerking voor het eindresultaat.

Elke bij publicatie vastgelegde module moet aan deze voorwaarden voldoen.

1. Ingeschakeld, met Kubernetes als doel en een geschikte slug.
2. Onveranderlijke image toegestaan door het omgevingsbeleid (`repository@sha256:<64 hex>`).
3. Actief en gecontroleerd profiel waarvan de hash exact overeenkomt met de poort, controle, resources, configuratiesleutels en netwerkregels.

De omgeving begrenst logfragmenten. De cache verwijdert ze na vijf minuten. Antwoorden bevatten `Cache-Control: private, no-store`. Eigen domeinen vereisen één transactie voor DNS, certificaten en OIDC-callbacks. De controller weigert domeinen en FQDN’s in `network_egress` zolang het netwerk de regels niet kan afdwingen.

Na verwijdering van alle Deployments, Services, HPA’s en ConfigMaps van de componenten wist de controller zijn status-ConfigMap. Herhaling van `DELETE` zonder status maakt alleen tijdelijke opruimgegevens aan. Bij nieuwe implementaties worden oude records met `phase=deleted` opgeruimd om het quotum van de naamruimte te beschermen.

### Instellingen van controller en worker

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

In productie deelt de webserver alleen de activeringsinstelling met de worker. De worker koppelt het controllertoken en de CA-bundel. Alleen de controllerpod heeft Kubernetes-rechten in de geïsoleerde applicatienaamruimte.

Een Kubernetes-`Lease` voert `deploy`, `action` en `undeploy` per implementatie na elkaar uit. De controller vernieuwt de lease tijdens wijzigingen, neemt een verlaten slot pas na afloop over en geeft het vrij onder Kubernetes-voorwaarden. Status en logs blijven zonder slot leesbaar.

- `RUNTIME_CONTROLLER_LEASE_DURATION_SECONDS` — 30 s
- `RUNTIME_CONTROLLER_LEASE_ACQUIRE_TIMEOUT_SECONDS` — 10 s → `429 runtime_busy` (worker probeert opnieuw)

### Verwijzingen naar geheimen

Gevoelige waarden zijn verboden in `configuration`. Alleen canonieke namen uit `RuntimeEnvironment.policy.allowed_secret_refs` zijn toegestaan in `secret_refs`. De controller zet die om naar `<RUNTIME_CONTROLLER_SECRET_NAME_PREFIX>-<name>`. Neem `ioarrapp-` nooit op in een verwijzing.

De controller kan geen Secrets lezen. Hij heeft alleen `get` op de ConfigMap `ioarrhost-runtime-secret-catalog` van de beheerder in een aparte naamruimte. Vóór een wijziging moet elke JSON-vermelding de opgeloste naam en toegestane omgevingssleutels bevatten, zonder geheime waarden. Een lege catalogus of een ontbrekende of onjuiste vermelding blokkeert de wijziging. Kubernetes meldt ontbrekende Secrets of sleutels tijdens de uitrol zonder waarden te tonen.

Maak de echte Secrets aan, vervang de onveranderlijke catalogus en synchroniseer dezelfde logische namen met de omgeving.

```bash
python manage.py provision_runtime_environment \
  --allowed-secret-ref database \
  --allowed-secret-ref shared-api
```

- Zonder opties — beginnen met een lege lijst of de bestaande lijst behouden.
- `--allowed-secret-ref` — hele lijst vervangen.
- `--clear-allowed-secret-refs` — lijst expliciet wissen.

## Hulpmiddelen en applicaties beheren

### Modulefilters

- `?enabled=true|false`
- `?repository=Smartappli/IoARR` · `?repository=IoARR`
- `?repository_owner=Smartappli` · `?repository_name=IoARR`
- `?deployment_target=compose|kubernetes|swarm|external`
- `?has_public_route=true|false`

### Filters voor hulpmiddelen en applicaties

- `?enabled=true|false`
- `?module_slug=<slug>`
- `?search=<text>` — naam, slug, beschrijving, moduleslug

### Modulekoppelingen

- `POST /api/hosting/tools/{id}/attach-module/` → `{ "module_id": <id> }`
- `POST /api/hosting/tools/{id}/detach-module/` → `{ "module_id": <id> }`
- `GET /api/hosting/tools/{id}/modules/`
- `POST /api/hosting/applications/{id}/attach-module/` → `{ "module_id": <id> }`
- `POST /api/hosting/applications/{id}/detach-module/` → `{ "module_id": <id> }`
- `GET /api/hosting/applications/{id}/modules/`

Elke `HostedApplication` heeft een positieve, alleen leesbare `revision` en een sterke ETag zoals `"3"` in het detailantwoord. Stuur deze waarde in `If-Match` bij wijzigingen, publicaties en modulekoppelingen. Een echte wijziging verhoogt de revisie en probeert bij ingeschakelde Core NATS een melding te versturen. Dezelfde koppeling of ontkoppeling herhalen heeft geen effect.

`PATCH` · `PUT` · `DELETE` · `attach-module` · `detach-module` · publicatie

- `428` — ontbrekende header
- `400` — zwakke of ongeldige ETag
- `412` — verouderde revisie, huidige ETag in het antwoord

## Lokaal starten

Kopieer in `components/IoARRHost` zo nodig het voorbeeld, vervang de tijdelijke waarden en start Compose.

```bash
test -f .env || cp .env.example .env
```

```bash
docker compose up
```

- Granian ASGI — [http://localhost:8000](http://localhost:8000). Bij het starten draaien `migrate` + `collectstatic`.
- SQLite — `IOARRHOST_DB_PATH` (`/data/db.sqlite3`).
- `valkey` — statuscontrole en persistent volume.
- APISIX wacht op een werkende Django-API voordat het routes vrijgeeft.

## Beveiliging en productie

- Vervang alle tijdelijke waarden, inclusief `replace-me`. Stel alleen APISIX extern beschikbaar.
- `DJANGO_ALLOWED_HOSTS` — lege waarden en `*` blokkeren het starten.
- `IOARRHOST_API_TOKENS` — leestoegang voor serviceaccounts. `IOARRHOST_ADMIN_API_TOKENS` — beheer.
- OIDC — `IOARRHOST_OIDC_INTROSPECTION_URL`, `IOARRHOST_OIDC_ISSUER`, `IOARRHOST_OIDC_AUDIENCE`, `IOARRHOST_OIDC_READ_GROUPS`, `IOARRHOST_OIDC_ADMIN_GROUPS` en vertrouwelijke clientgegevens.

Introspectie controleert de status van het token, de uitgever, de doelgroep en het lidmaatschap vóór authenticatie. Alleen de claim op het hoogste niveau uit `IOARRHOST_OIDC_GROUPS_CLAIM` (standaard `groups`) geeft groepsrechten. De volgende claims verlenen geen rechten. Directe blijvende ACL’s vereisen aparte toewijzing.

`scope` · `scp` · `roles` · `realm_access.roles`

### APISIX

- `APISIX_ROUTE_ALLOWED_UPSTREAM_HOSTS` en/of `APISIX_ROUTE_ALLOWED_UPSTREAM_SUFFIXES`
- `APISIX_ROUTE_ALLOWED_UPSTREAM_PORTS`
- `APISIX_ROUTE_ALLOWED_UPSTREAMS` — exacte paren `host:port`

Vereis een DNS-naam binnen de toegestane domeingrenzen, een toegestane poort en een expliciet paar. Dit voorkomt willekeurige combinaties van hosts en poorten. IP-adressen, `localhost` en metatekens zijn uitgesloten. Zonder beleid is dynamische publicatie in productie geblokkeerd. Tijdens ontwikkeling komen de standaardwaarden uit manifesten en `APISIX_UPSTREAM_HOST`. `APISIX_ROUTE_RESERVED_PATH_PREFIXES` vult de vaste gereserveerde prefixen aan.

**`409` · `code=route_revocation_unavailable`**

IoARRHost beschouwt elke `Module` met een volledig routeringsdrietal als mogelijk gepubliceerd. Uitschakelen, verwijderen, hernoemen en wijzigen van pad of doel zijn geblokkeerd. Andere metadata blijven bewerkbaar. Modules zonder openbare route kun je verwijderen. Externe verwijdering heft de blokkade niet op. Intrekken vereist een geautoriseerde APISIX-`DELETE` met voorwaarde en duurzaam auditrecord. Rechtstreekse ingrepen via de beheer-API omzeilen die controles en vereisen een apart draaiboek.

### Webhooks, database en afhankelijkheden

- GitHub — `GITHUB_WEBHOOK_SECRET`, `GITHUB_ALLOWED_REPOSITORIES=Smartappli/IoARR`, `X-GitHub-Delivery` (ontdubbeling gedurende 24 uur).
- Productie vereist PostgreSQL en weigert SQLite — `IOARRHOST_DATABASE_SSLMODE=verify-full`, `IOARRHOST_DATABASE_SSLROOTCERT`.
- De image installeert `requirements.lock` met `--require-hashes`. Genereer het bestand na wijzigingen opnieuw uit `uv.lock`.

```bash
uv export --frozen --no-dev --no-emit-project --format requirements.txt --output-file requirements.lock
```

## ASGI, cache en sessies

- Alleen ASGI, geen WSGI-ingang — `ioarrhost.asgi:application`.
- `granian --interface asgi ioarrhost.asgi:application`
- `SESSION_ENGINE=django.contrib.sessions.backends.cached_db` — opslag in de database en Valkey-cache.
- `CACHES["default"]` → `VALKEY_URL`. Alleen geïsoleerde ontwikkeling — `redis://valkey:6379/1`. Productie vereist TLS (`rediss://<host>:6380/1`).
- Statische bestanden — `ServeStatic` + `CompressedManifestStaticFilesStorage`.

## Interne berichten (NATS)

| Variabele | Standaardwaarde |
| --- | --- |
| `NATS_URL` | `nats://nats:4222` |
| `NATS_STREAM` | `ioarrhost` |
| `NATS_SUBJECT_PREFIX` | `ioarrhost` |
| `NATS_ENABLED` | `false` |

Gebeurtenisonderwerpen tussen diensten

- `ioarrhost.hosting.module.created`
- `ioarrhost.hosting.tool.version-released`
- `ioarrhost.gateway.route.publish.requested`

Consumer — `python -m apps.common.events.worker`.

## GitHub-workflows

De monorepo gebruikt [Component CI](../../.github/workflows/components.yml). De volgende definities in de eigen map `.github/workflows/` van de component beschrijven de afzonderlijke controles.

- [CI Django IoARRHost](.github/workflows/ci.yml) — Linux, macOS, Windows · Python 3.12–3.14 · migratiecontroles, tests, dekking en compilatie (`coverage.xml`).
- [SonarCloud](.github/workflows/sonarcloud.yml) — Ubuntu, Python 3.14, `SonarSource/sonarqube-scan-action`, [`sonar-project.properties`](sonar-project.properties).
- [Validate APISIX Routes](.github/workflows/apisix-routes-validate.yml) — JSON en de basisroutes, IoARRIoT en IoARRData controleren.
- [Validate Hosting Manifests](.github/workflows/hosting-manifests-validate.yml) — manifesten, APISIX-routes en Renovate-scans controleren, strikte imagetags voor `production_ready=true`.
- [Pre-commit](.github/workflows/pre-commit.yml) — `uv run pre-commit run --all-files --show-diff-on-failure` (Ruff `--select ALL`, `ruff-format`).

De volgende opdrachten worden uitgevoerd op een geïsoleerde CI-runner. De optie `--system` installeert de pakketten in de Python-omgeving van die runner.

```bash
uv pip install --system -r requirements.txt
uv pip install --system -e .
uv pip install --system coverage
uv run python manage.py makemigrations --check --dry-run
DJANGO_SETTINGS_MODULE=ioarrhost.settings.test uv run coverage run manage.py test tests --verbosity 2
uv run coverage report --fail-under=80
uv run coverage xml -o coverage.xml
```

### Automatisch afhankelijkhedenbeheer

- [Dependabot](.github/dependabot.yml) — wekelijks (Python, Rust, Go, Docker Compose, GitHub Actions). `runtime-risk` — pip in de hoofdmap, Compose en Actions.
- [Renovate](.github/workflows/renovate.yml) — reguliere expressies herkennen Docker-images in `manifests/modules/*.json` (`smartappli-ghcr`, `public-image`). Keur hoofdversies goed in het Dependency Dashboard. Gebruik voor rechten en triggers bij voorkeur `secrets.RENOVATE_TOKEN` met `github.token` als terugval.
- [`manifests/repositories/ioarr.json`](manifests/repositories/ioarr.json) — legt de bron vast via de Git-commit-SHA.
- Impliciete tags, `latest` en `local-placeholder` vereisen `production_ready=false`. Gebruik in productie een expliciete releasetag of hash.

## Zichtbaarheid van datasets

Meld je aan op `/hosting/manage/`. Items moeten actief zijn (`enabled=true`) en rechtstreeks (`dataset.users`) of via een groep (`dataset.groups`) zijn toegewezen. Supergebruikers zien alle actieve items. De API hanteert dezelfde beperkingen voor accounts zonder staff-status. Personeel ziet alle items en mag de catalogus bewerken.

- Filters — `enabled`, `module_slug`, `search`, `ordering`.
- Alleen personeel — `user_id`, `group_id`, ACL `user_ids`, `group_ids`.
- Schrijven vereist staff-status of een gelijkwaardig beheerderstoken.

Deze lijsten regelen alleen de zichtbaarheid in de catalogus. [IoARRData](../IoARRData/README.nl.md) controleert de eigen beheerdersgroep voor GPS- en Sensor-gebeurtenissen voor de hele dienst, onafhankelijk van datasets, waargenomen objecten en rijen.

### Een stabiele OIDC-identiteit aanmaken

Directe ACL’s gebruiken een stabiele lokale sleutel uit `issuer + sub`. De veranderlijke `preferred_username` wordt genegeerd. De claim `groups` kan overeenkomen met bestaande Django-groepen. Een statisch servicetoken behoudt de technische `username` en ziet zonder passende lokale identiteit of groep geen items.

Na `python manage.py migrate` kan een supergebruiker of een beheerderstoken uit `IOARRHOST_ADMIN_API_TOKENS` dit verzoek zonder geheimen indienen.

`POST /api/iam/oidc-identities/`

```json
{
  "issuer": "https://identity.example.com/realms/ioarr",
  "subject": "248289761001",
  "display_name": "Ada Operator",
  "email": "ada@example.com"
}
```

De waarde `issuer` moet exact overeenkomen met `IOARRHOST_OIDC_ISSUER`. Gebruik canoniek HTTPS met schema en host in kleine letters, zonder inloggegevens, query, fragment, puntsegmenten of expliciete poort 443. Ontbrekende, ongeldige of afwijkende instellingen geven `400`. Het subject mag niet leeg zijn of met witruimte beginnen of eindigen.

De API berekent `oidc:<sha256(issuer + NUL + sub)>` en koppelt de sleutel aan een technische Django-`User` zonder staff- of supergebruikersrechten en zonder bruikbaar wachtwoord. Extra velden zoals de berekende sleutel, wachtwoorden en OIDC-tokens worden geweigerd.

- `201` — `created=true`, `user_id`, `acl_username`.
- `200` — `created=false`. Alleen `display_name` en `email` kunnen wijzigen. Controleer `metadata_updated`.
- `409` — lokale sleutel bezet of koppeling inconsistent.
- `GET /api/iam/oidc-identities/` — identiteiten en leesbare namen (`Cache-Control: no-store`).

Voeg de ontvangen `user_id` toe aan `user_ids` in een `PATCH` voor de dataset met de huidige ETag in `If-Match`. `GET /api/iam/users/` bevat een leesbaar veld `oidc_identity` dat null kan zijn. De gebruikers-API geeft `409` bij het wijzigen van naam of rechten, het instellen van een wachtwoord of het verwijderen van dit technische account.

`oidc_identity` → `display_name`, `email`, `issuer`, `subject`, `label`.

### Een OIDC-identiteit verwijderen

`DELETE /api/iam/oidc-identities/{id}/` · `Cache-Control: no-store`

Alleen supergebruikers mogen deze aanvraag zonder inhoud versturen. De API vergrendelt identiteit en gebruiker. Een directe dataset-ACL, groep, recht of ongeldige koppeling met het verwachte account zonder wachtwoord of privileges blokkeert verwijdering met `409`. Anders verwijdert de API beide records atomair (`204`). Een herhaling geeft `404`.

`iam.oidc_acl_identity.deprovisioned` — alleen lokale ID’s, ondoorzichtige ACL-sleutel en actor. Geen onbewerkte `subject`.

### Datasetrevisies en audit

De details bevatten `revision`, `updated_at` en een sterke ETag. Stuur deze mee in `If-Match` voor `PATCH`, `PUT` en `DELETE`. IoARRInterface vraagt bevestiging vóór verwijdering. Ontbrekende, ongeldige en verouderde tags geven respectievelijk `428`, `400` en `412`. Bij een verouderde tag bevat het antwoord de huidige ETag en revisie. Alleen een exacte overeenkomst verwijdert het item (`204`).

Met Core NATS proberen aanmaak, wijziging en verwijdering `hosting.dataset.*` met actor en revisie te versturen. De Kubernetes-basis gebruikt `NATS_ENABLED=false`. Deze ontwikkelmeldingen hebben geen transactionele uitgaande wachtrij of blijvende ontvangstbevestiging. Voor [productie](../../docs/production-readiness.md) zijn duurzame auditgegevens met actor en aanvraag en bewijs van herstel vereist.
