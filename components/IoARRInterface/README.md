# IoARRInterface

**English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Nederlands](README.nl.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![GitHub Pages](https://img.shields.io/badge/docs-IoARR-006451)](https://smartappli.github.io/IoARR/)

[IoARR](../../README.md) · [Handbook](https://smartappli.github.io/IoARR/en/) · [Interactive labs](https://smartappli.github.io/IoARR/lab.html#en/31-revisions)

Use IoARRInterface to look up a field station, check a deployment or find a dataset. The console sends each request to the module that owns the data. The list below shows which API handles each task.

- [IoARRHost](../IoARRHost/README.md) — application catalog, immutable release metadata, asynchronous Kubernetes reconciliation, APISIX routes and health checks.
- [IoARRIoT](../IoARRIoT/README.md) — devices, telemetry and edge operations.
- [IoARRData](../IoARRData/README.md) — data ingestion, cataloging and lineage.
- [IoARRInterface](../../docs/en/06-interface.md) — navigation between the operations exposed by each API.

## Technology

The console uses Vite, React and TypeScript. A single global stylesheet adapts the layout to the screen size.

## Local development

Run the following commands in `components/IoARRInterface`.

```bash
npm install
npm run dev
```

Open [http://127.0.0.1:5173](http://127.0.0.1:5173).

## Tests and CI

```bash
npm run typecheck
npm run test:unit
npm run test:integration
npm run test:coverage
npm run build
```

Unit tests cover connection probes, the same-origin API client, authentication failures and consistent handling of API errors. Integration tests render the React console with controlled responses from all three backends. They check navigation, reads and writes without exposing bearer tokens to browser code.

After building, start the preview server on port `4173`.

```bash
npm run preview -- --host 127.0.0.1
```

In a second terminal, activate your Python virtual environment and run Selenium. GitHub Actions also checks types, tests and builds on pull requests and pushes to `main`.

```bash
python -m pip install -r requirements-e2e.txt
npm run test:selenium
```

## Local module services

Configure each module as described in its README. From `components/IoARRInterface` run each pair of commands in a separate PowerShell window. If an API stops, the console stays open and marks its probe as offline.

```powershell
Set-Location ../IoARRHost
docker compose up

Set-Location ../IoARRIoT
docker compose -f docker-compose.yml -f docker-compose.dev.yml up management-console

Set-Location ../IoARRData
docker compose up core gps sensor
```

## API configuration

By default, the Vite development server proxies these paths.

```text
/ioarrhost       -> http://127.0.0.1:8000
/ioarriot        -> http://127.0.0.1:8090
/ioarrdata/core  -> http://127.0.0.1:7000
/ioarrdata/gps   -> http://127.0.0.1:7001
/ioarrdata/sensor -> http://127.0.0.1:7002
```

Create `.env.local` only if the services run elsewhere.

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

Defaults · [`src/config/moduleRegistry.ts`](src/config/moduleRegistry.ts) · [`vite.config.ts`](vite.config.ts)

Authenticated requests use the operator’s same-origin session. In production oauth2-proxy and APISIX translate the HttpOnly session into a bearer token. IoARRHost, IoARRIoT and all three IoARRData services validate it before checking roles. **Never put a token in `VITE_*`.** Vite includes those values in the public bundle.

Nginx Basic Auth can protect a staging URL. It supplies neither an OIDC identity nor module roles. On a VPS with Basic Auth alone, public probes work while applications, datasets, scientific metadata, events and IAM return `401`. Configure [OIDC and oauth2-proxy](../../docs/en/03-access.md) before allowing external changes. Never share an administrator token across browsers.

## Current scope

### Navigation and devices

The home page lists IoARRHost, IoARRIoT and IoARRData. The sidebar opens shareable workspaces at `#/modules/{module}/{area}`. Reloading, Back and Forward preserve the selection. Live checks cover all five APIs. The interface distinguishes loading, empty results, read-only access, expired sessions and API errors.

IoARRIoT stores device registrations, applies conditional configuration changes and asks for confirmation before retirement. The server handles bounded pagination and search at `/ioarriot/api/devices`. Changes use strong revision ETags.

### Applications, deployments and routes

Create applications in IoARRHost. Metadata changes and release publication use the displayed strong ETag. On `412`, the form retains your entries until you reload and review the current revision. Publishing freezes release metadata. Deployment requires a separate request for a version and an environment.

Deploy, configure, scale, start, stop, restart and undeploy requests carry strong ETags and unique idempotency keys. The console displays desired and observed states separately and polls queued operations until reconciliation confirms success or failure.

Each component shows status, scaling policies and bounded log snapshots. Configure non-sensitive environment variables and logical secret references. Only the server resolves them. The browser never collects secret values, vault paths, Kubernetes Secret names or bearer tokens.

Route metadata is read-only. Preview an APISIX route with `dry_run`, then confirm publication with the preview’s strong ETag in `If-Match`. A changed preview or one for another module cannot authorize publication. Disabled modules allow neither action.

### Datasets and scientific observations

In the IoARRData workspace, staff manage IoARRHost catalog entries and access lists through `/ioarrhost/api/hosting/dataset-principals/`. Creation, metadata edits and confirmed deletion are available. Edits and deletions require the displayed ETag in `If-Match`. Only IoARRHost superusers can provision an OIDC issuer and subject. This form never asks for credentials, client secrets, API keys or tokens.

Catalog permissions only affect visibility in IoARRHost. IoARRData checks staff or administrator access to events across the whole service, independently of datasets and rows.

- **Experiments** — Staff can create, read, edit and delete experiments linked to an existing project UUID and a validated list of observed-object UUIDs.
- **Sensors** — Staff manage generic and GPS sensor metadata. Measurements, positions or observed-object links block deletion.
- **GPS / Sensor** — The 20 latest observations are read-only. With `summary=true`, the API omits `payload` and `metadata`.

### Limits and production readiness

Demo mode uses synthetic metrics and workflows. Module APIs supply live status, device and application records, deployments, routes, datasets, experiments, sensors, GPS and permissions. Custom domains, tenant quotas, maps, bulk import and acquisition, retention and routing rules, lineage, audit evidence, billing and support await stable service APIs.

Development tests alone cannot authorize production. Meet the [release criteria](../../docs/production-readiness.md), including OIDC role mapping, TLS, external secrets at the gateway, persistent databases with backups, auditing and rate limits.
