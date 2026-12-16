# IoARRHost

**English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Nederlands](README.nl.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![GitHub Pages](https://img.shields.io/badge/docs-IoARR-006451)](https://smartappli.github.io/IoARR/)

[IoARR](../../README.md) · [Handbook](https://smartappli.github.io/IoARR/en/) · [Interactive labs](https://smartappli.github.io/IoARR/lab.html#en/35-release)

Which version did you publish, and which one is running? IoARRHost keeps the application catalog and immutable release records for [Smartappli/IoARR](../../README.md). It checks service health and manages Apache APISIX routes. Granian serves the Django 6 application over ASGI.

Publishing a release freezes image digests and verified runtime profiles. Deploying a reviewed version to Kubernetes requires an explicit runtime API request. A worker and an isolated controller reconcile the operation asynchronously. Image builds, custom domains and tenant quotas are outside this service.

## Responsibilities and architecture

Register modules that operators can enable (`apps.hosting.Module`), synchronize the application state with GitHub and publish APISIX routes on demand or through signed GitHub webhooks.

```mermaid
flowchart TD
  GitHub["Smartappli/IoARR"] -->|webhook / API| App["Django 6 ASGI + Granian"]
  App --> Hosting["apps.hosting"]
  App --> Gateway["apps.gateway"]
  App --> Valkey["Valkey"]
  Gateway -->|Admin API| APISIX["Apache APISIX"]
  APISIX --> Services["Upstream modules"]
  Hosting --> Queue[("Operation queue")]
  Queue --> Worker["process_runtime_operations"]
  Worker -->|TLS| Controller["runtime-controller"]
  Controller --> Kubernetes
```

| Directory | Purpose |
| --- | --- |
| [`ioarrhost/settings/`](ioarrhost/settings/) | Settings (`base`, `dev`, `prod`, `env`) |
| [`apps/hosting/`](apps/hosting/) | Catalog and REST API for modules, applications, releases and datasets |
| [`apps/gateway/`](apps/gateway/) | GitHub and APISIX integration and orchestration |
| [`infra/apisix/`](infra/apisix/) | Standalone APISIX route example |

## Key endpoints

### Health and gateway

- `GET /api/gateway/health/live/` — local process only, no external dependencies.
- `GET /api/gateway/health/ready/` — PostgreSQL + Valkey. `503` if either is unavailable.
- `GET /api/gateway/health/` — compatibility alias for readiness.
- `POST /api/gateway/github/sync/` — get the latest commit for an allowed repository. The name must match the configuration. GitHub receives the branch as a query parameter.
- `GET /api/gateway/github/repositories/` — repositories, allowed events, mapped modules and public routes.
- `POST /api/gateway/github/webhook/` — signed route publication. Required headers — `X-Hub-Signature-256`, `X-GitHub-Event`, `X-GitHub-Delivery`. Process each delivery at most once in 24 hours.

### Preview and publish APISIX routes

`POST /api/gateway/apisix/publish/`

1. `dry_run=true` — preview the payload without calling the APISIX Admin API. The body and `ETag` header contain the same deterministic strong ETag.
2. `dry_run=false` — send this exact ETag in `If-Match`. APISIX receives the payload that passed the comparison.

| HTTP | Reason |
| --- | --- |
| `428` | Missing precondition |
| `400` | Invalid ETag |
| `412` | Payload changed since preview |
| `409` · `code=module_disabled` | Disabled database module, including preview. No manifest fallback. |
| `400` · `code=module_unknown` | Slug absent from database and manifests |
| `409` · `code=module_not_production_ready` | Production requires a reviewed manifest with `production_ready=true` |

Production routes inherit monitoring plugins. Only IoARRHost, IoARRIoT and the three IoARRData layers receive the OIDC token as `Authorization` and introspect it. Other targets strip `Authorization` and `X-Forwarded-Access-Token`. Development retains the incoming authorization header and enables OpenTelemetry only with a local collector.

Before preview and publication, IoARRHost rejects ambiguous or encoded paths and exact, parent or child overlaps with bootstrap routes or other active modules. Only bootstrap can create or replace its declared routes, even for an identical slug, path and upstream. Reserved prefixes follow.

`/oauth2` · `/healthz` · `/readyz` · `/apisix` · `/ioarrhost` · `/ioarriot` · `/ioarrdata`

### Catalog and administration

- `GET/POST /api/hosting/modules/` — manage hosted modules.
- `GET/POST /api/hosting/tools/` — tools linked to one or more modules.
- `GET/POST /api/hosting/applications/` — applications with multiple modules, independent of deployment.
- `POST /api/hosting/autodiscover/` — discover modules, tools and applications from manifests.
- `GET /hosting/manage/` — manage modules, tools, visible datasets, applications and discovery.
- `POST /i18n/setlang/` — change the interface language.

### Kubernetes deployments

- `GET /api/hosting/runtime-environments/` — allowed environments and capabilities.
- `GET/POST /api/hosting/deployments/` — desired and observed state, asynchronous creation. Filters — `application_id`, `environment`, `observed_state`, `active=true|false`. [IoARRInterface](../IoARRInterface/README.md) reads every active page so deleted entries cannot hide manageable deployments.
- `GET/PATCH/DELETE /api/hosting/deployments/{uuid}/` — read, conditionally configure or undeploy using a strong ETag.
- `POST /api/hosting/deployments/{uuid}/actions/` — `start`, `stop`, `restart`, `scale` (as supported by the environment).
- `GET /api/hosting/deployments/{uuid}/operations/` · `GET /api/hosting/operations/{uuid}/` — persistent operation history. Active operations appear first for recovery after a reload.
- `POST /api/hosting/deployments/{uuid}/log-requests/` — one temporary, bounded component log snapshot at a time per deployment. Actions, changes and removal remain available.

### Datasets and identity management

- `GET/POST /api/hosting/datasets/` — catalog and visibility lists.
- `GET /api/hosting/dataset-principals/` · APISIX `GET /ioarrhost/api/hosting/dataset-principals/` — staff-only ACL editor directory. Returns identifiers, labels, relevant email addresses, status, identity types, group names and a separate OIDC provisioning permission flag. No claims, permission lists or tokens.
- `GET/POST /api/iam/users/` — users, groups, permissions and `set-password`.
- `GET/POST /api/iam/oidc-identities/` — list and provision technical OIDC identities for ACLs, superusers only.
- `GET/POST /api/iam/groups/` — groups, roles and permissions.
- `GET /api/iam/permissions/` — Django permission catalog.
- `GET /iam/manage/` — IAM administration console.

## Client SDKs for tools and applications

Run examples from `components/IoARRHost`. `YOUR_TOKEN` is a placeholder. Use local credentials and keep them out of Git.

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

## Hosting and gateway manifests

| Source | Required | Optional |
| --- | --- | --- |
| `manifests/modules/*.json` | `name`, `slug`, `image` | `branch`, `repository_owner`, `repository_name`, `source_path`, `deployment_target`, `public_path`, `upstream_host`, `upstream_port`, `healthcheck_path`, `contract_topics`, `production_ready`, `enabled` |
| `manifests/tools/*.json`, `manifests/applications/*.json` | `name`, `slug` | `description`, `enabled`, `module_slugs`, `version` (SemVer), `version_notes` |

Repository manifests ([`manifests/repositories/*.json`](manifests/repositories/))

- `repository_full_name`, `allowed_events`
- `source_dependency` (`type`, `repository_full_name`, `versioning`, `version`, `ref`, `commit_sha`)
- `path_mappings` (`prefix`, `module_slug`)
- `route_defaults` (`module_slug`, `public_path`, `upstream_host`, `upstream_port`)

Discovery creates or updates `Module`, `Tool` and `HostedApplication`, synchronizes links and records an immutable release when `version` is present. Application revisions advance only when metadata, links or the current release change. Replaying identical content does nothing. Reusing a version with different notes rolls back discovery.

Repository manifests map GitHub webhooks to modules and define default APISIX routes without creating database records. Each `source_path` in `Smartappli/IoARR` needs a matching entry in `path_mappings`.

### Management interface languages

`/hosting/manage/` — The language selector supports Arabic, simplified Chinese, English, French, Russian and Spanish.

[`locale/<lang>/LC_MESSAGES/django.po`](locale/)

## Tool and application releases

`Tool` / `HostedApplication` — current release (`current_version`), publication date (`released_at`), history (`versions`). Filter — `?current_version=<semver>`.

- `GET /api/hosting/tools/{id}/versions/`
- `POST /api/hosting/tools/{id}/versions/` — `{ "version": "1.2.3", "notes": "...", "source": "manual" }`
- `GET /api/hosting/applications/{id}/versions/`
- `POST /api/hosting/applications/{id}/versions/` — `If-Match` (current strong application ETag).

| HTTP | Publication result |
| --- | --- |
| `201` | New release. Only publishing can advance the two read-only catalog fields. |
| `200` | Same number, `notes` and `source`. Return the existing release without changing dates, advancing the revision, emitting an event or reverting the catalog pointer. |
| `409` · `code=version_conflict` | Different metadata for the same number. No changes. |

Recording history, freezing the runtime snapshot by digest, updating the catalog pointer and incrementing `HostedApplication.revision` are atomic. The same row lock protects `If-Match`. Successful responses include the current ETag, even for an exact retry with the current revision. A release only becomes eligible for deployment if all images and profiles qualify.

## Kubernetes runtime

The runtime returns `503` until `IOARRHOST_RUNTIME_ENABLED=true`. The web server validates profiles and stores durable operations without Kubernetes credentials. A separate worker leases a queued operation and calls the internal controller over TLS with a bearer token. Run continuously or once.

```bash
python manage.py process_runtime_operations
python manage.py process_runtime_operations --once
```

| Worker endpoint | Check |
| --- | --- |
| `/health/ready` | Recent processing loop and access to the queue database |
| `/health/live` | Fail after two heartbeat timeouts so Kubernetes can restart a stalled worker |
| `/metrics` | Queue depth and age by state, operation types, expired leases and active controller failures |

The worker uses a dedicated listener. Metric labels exclude application, deployment and idempotency IDs. The controller also exposes `/metrics` over TLS to check Kubernetes access. NetworkPolicy allows only the Prometheus scraper.

### Operation lifecycle

Each mutation requires an `Idempotency-Key` of 8 to 128 safe characters. Use the `HostedApplication` ETag for creation and the deployment ETag for configuration, actions, log requests and deletion. `202` means queued. Read the operation for the final outcome.

Every module captured at publication must meet these conditions.

1. Enabled, Kubernetes target and runtime-compatible slug.
2. Immutable image allowed by environment policy (`repository@sha256:<64 hex>`).
3. Enabled, verified profile whose digest matches the exact port, probe, resources, configuration keys and network rules.

The environment limits each log snapshot. The cache deletes it after five minutes. Responses carry `Cache-Control: private, no-store`. Custom domains require a common transaction for DNS, certificates and OIDC callbacks. The controller rejects domains and FQDN entries in `network_egress` until network enforcement is available.

After removal, the controller deletes its state ConfigMap once all component Deployments, Services, HPAs and ConfigMaps are gone. Retrying `DELETE` without state recreates only temporary cleanup state. Admission of new deployments reclaims old `phase=deleted` records to protect namespace quotas.

### Controller and worker settings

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

In production, only the enable flag is shared with the web server. The worker mounts the controller token and CA bundle. Only the controller pod holds Kubernetes permissions in the isolated application namespace.

A Kubernetes `Lease` serializes `deploy`, `action` and `undeploy` for each deployment. The controller renews the lease during changes, takes over an abandoned lock only after expiration and releases it with Kubernetes preconditions. Status and log reads need no lock.

- `RUNTIME_CONTROLLER_LEASE_DURATION_SECONDS` — 30 s
- `RUNTIME_CONTROLLER_LEASE_ACQUIRE_TIMEOUT_SECONDS` — 10 s → `429 runtime_busy` (worker retries)

### Secret references

Sensitive values are forbidden in `configuration`. Only canonical names from `RuntimeEnvironment.policy.allowed_secret_refs` may appear in `secret_refs`. The controller resolves each as `<RUNTIME_CONTROLLER_SECRET_NAME_PREFIX>-<name>`. Never include `ioarrapp-` in a reference.

The controller cannot read Secrets. It can only `get` the operator ConfigMap `ioarrhost-runtime-secret-catalog` in a separate namespace. Before a change, each JSON entry must specify the resolved name and allowed environment keys without secret values. An empty catalog, missing entry or mismatch blocks the change. Kubernetes reports missing Secrets or keys during rollout without exposing values.

Provision the actual Secrets, replace the immutable catalog and synchronize the same logical names with the environment.

```bash
python manage.py provision_runtime_environment \
  --allowed-secret-ref database \
  --allowed-secret-ref shared-api
```

- No options — start with an empty list or keep the existing list.
- `--allowed-secret-ref` — replace the whole list.
- `--clear-allowed-secret-refs` — explicitly clear the list.

## Manage tools and applications

### Module filters

- `?enabled=true|false`
- `?repository=Smartappli/IoARR` · `?repository=IoARR`
- `?repository_owner=Smartappli` · `?repository_name=IoARR`
- `?deployment_target=compose|kubernetes|swarm|external`
- `?has_public_route=true|false`

### Tool and application filters

- `?enabled=true|false`
- `?module_slug=<slug>`
- `?search=<text>` — name, slug, description, module slug

### Module links

- `POST /api/hosting/tools/{id}/attach-module/` → `{ "module_id": <id> }`
- `POST /api/hosting/tools/{id}/detach-module/` → `{ "module_id": <id> }`
- `GET /api/hosting/tools/{id}/modules/`
- `POST /api/hosting/applications/{id}/attach-module/` → `{ "module_id": <id> }`
- `POST /api/hosting/applications/{id}/detach-module/` → `{ "module_id": <id> }`
- `GET /api/hosting/applications/{id}/modules/`

Each `HostedApplication` has a positive read-only `revision` and a strong ETag such as `"3"` on detail responses. Send that exact value in `If-Match` for changes, publication and module links. Actual changes increment the revision and attempt a Core NATS notification when enabled. Repeating an existing attachment or detachment has no effect.

`PATCH` · `PUT` · `DELETE` · `attach-module` · `detach-module` · publication

- `428` — missing header
- `400` — weak or malformed ETag
- `412` — stale revision, current ETag returned

## Local startup

From `components/IoARRHost`, copy the template if needed, replace the placeholders and start Compose.

```bash
test -f .env || cp .env.example .env
```

```bash
docker compose up
```

- Granian ASGI — [http://localhost:8000](http://localhost:8000). Startup runs `migrate` + `collectstatic`.
- SQLite — `IOARRHOST_DB_PATH` (`/data/db.sqlite3`).
- `valkey` — health check and persistent volume.
- APISIX waits for a healthy Django API before exposing routes.

## Security and production

- Replace all placeholders including `replace-me`. Expose only APISIX at the edge.
- `DJANGO_ALLOWED_HOSTS` — empty values and `*` prevent startup.
- `IOARRHOST_API_TOKENS` — service account reads. `IOARRHOST_ADMIN_API_TOKENS` — administration.
- OIDC — `IOARRHOST_OIDC_INTROSPECTION_URL`, `IOARRHOST_OIDC_ISSUER`, `IOARRHOST_OIDC_AUDIENCE`, `IOARRHOST_OIDC_READ_GROUPS`, `IOARRHOST_OIDC_ADMIN_GROUPS` and confidential client credentials.

Introspection checks token activity, issuer, audience and membership before authenticating a request. Only the top-level claim named by `IOARRHOST_OIDC_GROUPS_CLAIM` (default `groups`) grants group access. The following claims never grant privileges. Direct, persistent ACLs require separate provisioning.

`scope` · `scp` · `roles` · `realm_access.roles`

### APISIX

- `APISIX_ROUTE_ALLOWED_UPSTREAM_HOSTS` and/or `APISIX_ROUTE_ALLOWED_UPSTREAM_SUFFIXES`
- `APISIX_ROUTE_ALLOWED_UPSTREAM_PORTS`
- `APISIX_ROUTE_ALLOWED_UPSTREAMS` — exact pairs `host:port`

Require a DNS name on an allowed domain boundary, an allowed port and an explicit pair. This prevents mixing hosts and ports from different entries. IP addresses, `localhost` and metacharacters are rejected. No policy means no dynamic publication in production. Development derives defaults from manifests and `APISIX_UPSTREAM_HOST`. `APISIX_ROUTE_RESERVED_PATH_PREFIXES` extends the built-in reserved prefixes.

**`409` · `code=route_revocation_unavailable`**

IoARRHost treats every `Module` with a complete routing triple as potentially published. It blocks disabling, deleting, renaming or changing its path or upstream. Other metadata remain editable. Modules without a public route can be deleted. Removing a route externally cannot unlock this check. Route withdrawal needs an authorized APISIX `DELETE` with a precondition and a durable audit event. Direct Admin API changes bypass those safeguards and require a separate runbook.

### Webhooks, database and dependencies

- GitHub — `GITHUB_WEBHOOK_SECRET`, `GITHUB_ALLOWED_REPOSITORIES=Smartappli/IoARR`, `X-GitHub-Delivery` (24-hour deduplication).
- Production requires PostgreSQL and rejects SQLite — `IOARRHOST_DATABASE_SSLMODE=verify-full`, `IOARRHOST_DATABASE_SSLROOTCERT`.
- The image installs `requirements.lock` with `--require-hashes`. After dependency updates export the file from `uv.lock`.

```bash
uv export --frozen --no-dev --no-emit-project --format requirements.txt --output-file requirements.lock
```

## ASGI, cache and sessions

- ASGI only, no WSGI entry point — `ioarrhost.asgi:application`.
- `granian --interface asgi ioarrhost.asgi:application`
- `SESSION_ENGINE=django.contrib.sessions.backends.cached_db` — database persistence and Valkey cache.
- `CACHES["default"]` → `VALKEY_URL`. Isolated development only — `redis://valkey:6379/1`. Production requires TLS (`rediss://<host>:6380/1`).
- Static files — `ServeStatic` + `CompressedManifestStaticFilesStorage`.

## Internal messaging (NATS)

| Variable | Default |
| --- | --- |
| `NATS_URL` | `nats://nats:4222` |
| `NATS_STREAM` | `ioarrhost` |
| `NATS_SUBJECT_PREFIX` | `ioarrhost` |
| `NATS_ENABLED` | `false` |

Event subjects between services

- `ioarrhost.hosting.module.created`
- `ioarrhost.hosting.tool.version-released`
- `ioarrhost.gateway.route.publish.requested`

Consumer — `python -m apps.common.events.worker`.

## GitHub workflows

The monorepo runs [Component CI](../../.github/workflows/components.yml). The following definitions live in the component’s own `.github/workflows/` directory and describe its standalone checks.

- [CI Django IoARRHost](.github/workflows/ci.yml) — Linux, macOS, Windows · Python 3.12–3.14 · migration checks, tests, coverage and compilation (`coverage.xml`).
- [SonarCloud](.github/workflows/sonarcloud.yml) — Ubuntu, Python 3.14, `SonarSource/sonarqube-scan-action`, [`sonar-project.properties`](sonar-project.properties).
- [Validate APISIX Routes](.github/workflows/apisix-routes-validate.yml) — validate JSON and check core routes plus IoARRIoT and IoARRData.
- [Validate Hosting Manifests](.github/workflows/hosting-manifests-validate.yml) — cross-check manifests, APISIX routes, Renovate scans and strict image tags for `production_ready=true`.
- [Pre-commit](.github/workflows/pre-commit.yml) — `uv run pre-commit run --all-files --show-diff-on-failure` (Ruff `--select ALL`, `ruff-format`).

The following commands run on an isolated CI runner. The `--system` option installs packages in the runner’s Python environment.

```bash
uv pip install --system -r requirements.txt
uv pip install --system -e .
uv pip install --system coverage
uv run python manage.py makemigrations --check --dry-run
DJANGO_SETTINGS_MODULE=ioarrhost.settings.test uv run coverage run manage.py test tests --verbosity 2
uv run coverage report --fail-under=80
uv run coverage xml -o coverage.xml
```

### Dependency automation

- [Dependabot](.github/dependabot.yml) — weekly (Python, Rust, Go, Docker Compose, GitHub Actions). `runtime-risk` — root pip, Compose and Actions.
- [Renovate](.github/workflows/renovate.yml) — regular expressions scan Docker images in `manifests/modules/*.json` (`smartappli-ghcr`, `public-image`). Approve major versions in the Dependency Dashboard. Prefer `secrets.RENOVATE_TOKEN` over the fallback `github.token` for permissions and workflow triggers.
- [`manifests/repositories/ioarr.json`](manifests/repositories/ioarr.json) — pins the source by Git commit SHA.
- Implicit tags, `latest` and `local-placeholder` require `production_ready=false`. Use an explicit release tag or digest for production.

## Dataset visibility

Sign in to `/hosting/manage/`. Entries must be active (`enabled=true`) and assigned directly (`dataset.users`) or through a group (`dataset.groups`). Superusers see all active entries. The API applies the same restrictions to non-staff accounts. Staff can see all entries and edit the catalog.

- Filters — `enabled`, `module_slug`, `search`, `ordering`.
- Staff only — `user_id`, `group_id`, ACL `user_ids`, `group_ids`.
- Writes require staff or an equivalent admin token.

These lists only control catalog visibility. [IoARRData](../IoARRData/README.md) checks its own administrator group for GPS and Sensor events across the whole service, independently of datasets, observed objects and rows.

### Provision a stable OIDC identity

Direct ACL entries use a stable local key derived from `issuer + sub`. The mutable `preferred_username` is ignored. The `groups` claim can match existing Django groups. A static service token keeps its technical `username` and sees no entries without a matching identity or local group.

After `python manage.py migrate`, a superuser or an admin token from `IOARRHOST_ADMIN_API_TOKENS` can send this request without secrets.

`POST /api/iam/oidc-identities/`

```json
{
  "issuer": "https://identity.example.com/realms/ioarr",
  "subject": "248289761001",
  "display_name": "Ada Operator",
  "email": "ada@example.com"
}
```

The `issuer` must exactly match `IOARRHOST_OIDC_ISSUER`. Use canonical HTTPS with lowercase scheme and host, no credentials, query, fragment, dot segments or explicit port 443. Missing, invalid or mismatched configuration returns `400`. Supply a nonempty subject with no surrounding whitespace.

The API computes `oidc:<sha256(issuer + NUL + sub)>` and links it to a technical Django `User` without staff rights, superuser status or a usable password. The API rejects extra fields, including the computed key, passwords and OIDC tokens.

- `201` — `created=true`, `user_id`, `acl_username`.
- `200` — `created=false`. Only `display_name` and `email` can change. Check `metadata_updated`.
- `409` — occupied local key or inconsistent link.
- `GET /api/iam/oidc-identities/` — identities and readable labels (`Cache-Control: no-store`).

Add the returned `user_id` to `user_ids` in a dataset `PATCH` using the current ETag in `If-Match`. `GET /api/iam/users/` includes a nullable `oidc_identity` with human-readable details. The user API returns `409` on attempts to change the username or privileges, set a password or delete this technical account.

`oidc_identity` → `display_name`, `email`, `issuer`, `subject`, `label`.

### Remove an OIDC identity

`DELETE /api/iam/oidc-identities/{id}/` · `Cache-Control: no-store`

Only superusers can call this endpoint. Send no request body. The API locks the identity and user. A direct dataset ACL, group, permission or invalid link to the expected passwordless, unprivileged account blocks removal with `409`. Otherwise it deletes both records atomically (`204`). Repeating the request returns `404`.

`iam.oidc_acl_identity.deprovisioned` — local IDs, opaque ACL key and actor only. Never include the raw `subject`.

### Dataset revisions and audit

Dataset details include `revision`, `updated_at` and a strong ETag. Send it in `If-Match` for `PATCH`, `PUT` and `DELETE`. IoARRInterface asks for confirmation before deletion. Missing, invalid and stale tags return `428`, `400` and `412` respectively. A stale response includes the current ETag and revision. Only an exact match deletes the entry (`204`).

With Core NATS enabled, creations, changes and deletions attempt to send `hosting.dataset.*` with actor and revision. The Kubernetes baseline sets `NATS_ENABLED=false`. These development notifications have no transactional outbox or durable acknowledgment. [Production readiness](../../docs/production-readiness.md) requires persistent audit records linked to the actor and request, with evidence of recovery.
