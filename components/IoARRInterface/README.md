# IoARRInterface

IoARRInterface is the unified management console for the IoARR suite.

It is designed as a modular control plane:

- `IoARRHost` owns the application catalog, immutable version metadata, asynchronous Kubernetes runtime reconciliation, APISIX route publication and health probes.
- `IoARRIoT` keeps device, telemetry and edge operations isolated.
- `IoARRData` keeps ingestion, catalog and lineage operations isolated.
- `IoARRInterface` provides unified navigation for the management API contracts that are actually exposed.

IoARRHost exposes explicit, asynchronous runtime deployment contracts, bounded log snapshots and
component-scoped non-secret configuration, logical secret references and scaling policies. Custom
domain lifecycle and tenant quotas remain unavailable until their security and ownership contracts
are resolved.

## Stack

- Vite
- React
- TypeScript
- a single responsive global stylesheet for the current UI foundation

## Local development

```bash
npm install
npm run dev
```

The app starts on `http://127.0.0.1:5173`.

## Tests and CI

```bash
npm run typecheck
npm run test:unit
npm run test:integration
npm run test:coverage

# Avec le serveur de prévisualisation lancé sur le port 4173
python3 -m pip install -r requirements-e2e.txt
npm run test:selenium
npm run build
```

Unit tests cover runtime probes, the same-origin management client, authentication failures and API
error normalization. Integration tests render the React console against controlled IoARRHost,
IoARRIoT and IoARRData responses and verify navigation, reads and mutations without exposing bearer
tokens to browser code. GitHub Actions runs the same typecheck, test and build commands on pull
requests and pushes to `main`.

## Local module services

Start the module APIs in their own repositories before expecting live probes to pass:

```powershell
cd D:\projects\IoARRHost
docker compose up

cd D:\projects\IoARRIoT
docker compose -f docker-compose.yml -f docker-compose.dev.yml up management-console

cd D:\projects\IoARRData
docker compose up core gps sensor
```

If a service is stopped, IoARRInterface keeps rendering the console and marks the related probe as
offline.

## API configuration

By default the Vite dev server proxies module calls through local paths:

```text
/ioarrhost       -> http://127.0.0.1:8000
/ioarriot        -> http://127.0.0.1:8090
/ioarrdata/core  -> http://127.0.0.1:7000
/ioarrdata/gps   -> http://127.0.0.1:7001
/ioarrdata/sensor -> http://127.0.0.1:7002
```

Create `.env.local` only when the services run elsewhere:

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

Authenticated module calls use the same-origin operator session. In production, oauth2-proxy/APISIX
must translate that HttpOnly session into the module bearer identity; IoARRHost, IoARRIoT and the three
IoARRData services then validate that bearer before applying their own role checks. Tokens must never
be added to a `VITE_*` variable because Vite embeds those values in the public browser bundle.

An Nginx Basic Auth prompt protects a staging URL but does not establish the OIDC identity or module
roles required by the APIs. On a Basic-only VPS, public health probes work while applications,
datasets, scientific metadata/event listings and IAM correctly return `401`; do not solve that by
injecting one shared administrator token for every browser. Configure the documented
oauth2-proxy/OIDC boundary before enabling those external management mutations.

Default values are defined in `src/config/moduleRegistry.ts` and `vite.config.ts`.

## Current scope

The current development build provides:

- a responsive management shell;
- a home page showing all `IoARRHost`, `IoARRIoT` and `IoARRData` modules;
- dedicated, shareable workspaces selected from the left navigation, with canonical
  `#/modules/{module}/{area}` URLs that survive refresh and browser back/forward navigation;
- live API connection probes for `IoARRHost`, `IoARRIoT` and the three `IoARRData` layers;
- persistent IoARRIoT device registration, conditional configuration updates and confirmed retirement
  through `/ioarriot/api/devices`, using strong revision ETags for every mutation and bounded
  server-side pagination/search instead of loading the complete registry into the browser;
- IoARRHost application catalog creation, metadata updates and version publication guarded by the
  displayed strong revision ETag. Version metadata is never presented as a completed runtime
  deployment; a concurrent `412` keeps every entered release field visible until the operator
  explicitly reloads and reviews the authoritative application revision;
- asynchronous IoARRHost runtime deployment by application version and configured runtime
  environment, with desired and observed state kept separate. Deploy, configure, scale, start,
  stop, restart and undeploy requests use strong revision ETags and unique idempotency keys; queued
  operations are polled until success or failure instead of being shown as completed immediately;
- component-level runtime status and scaling summaries, bounded point-in-time log snapshots (never
  unbounded streaming), non-secret component environment variables and logical server-side secret
  references. The browser never collects a secret value, secret-manager path, Kubernetes Secret
  name or bearer token;
- read-only module route metadata, an APISIX `dry_run` preview and a separate confirmed route
  publication action bound to the preview's strong ETag through `If-Match`; changed or cross-module
  previews cannot authorize publication, and disabled modules cannot be previewed or published from
  the console;
- dataset catalogue creation, conditional metadata updates, confirmed deletion and access-list
  administration in the IoARRData workspace through the IoARRHost control plane, using the staff-only
  minimal `/ioarrhost/api/hosting/dataset-principals/` contract instead of the superuser IAM catalog.
  Dataset updates and deletion use the displayed strong revision ETag in `If-Match`, so a stale
  operator view cannot remove a newer catalogue entry; explicit OIDC issuer/subject provisioning is
  shown only to IoARRHost superusers and never collects credentials, client secrets, API keys or
  bearer tokens;
- staff-only IoARRData experiment CRUD, associating each experiment with an existing project UUID and
  a validated list of existing observed-object UUIDs;
- staff-only metadata CRUD for generic sensors and GPS sensors. Deletion is refused while related
  measurements, positions or observed-object links still exist, avoiding cascading scientific-data
  loss;
- the 20 most recent Sensor and GPS observations as compact read-only summaries. These requests use
  `summary=true`; raw `payload` and transport `metadata` are neither returned to nor rendered by the
  console;
- explicit loading, empty, read-only, expired-session and API-error states.

The production UI keeps immutable release metadata separate from runtime deployment state and never
claims that an accepted asynchronous operation has completed before reconciliation confirms it.
Custom domain lifecycle, map views, bulk scientific-data import/acquisition, retention or
routing-rule configuration, lineage, audit evidence, billing and support remain unavailable until
their owning services expose stable management API contracts. The optional demo mode still contains
synthetic metrics and operator workflow data; live connectivity, device, application, runtime,
route, dataset, experiment, sensor, GPS and access-right state comes from module APIs.

Dataset user/group lists control visibility of IoARRHost catalogue entries only. They do not grant or
deny access to IoARRData GPS or Sensor events. Event summaries are protected separately by IoARRData's
staff/admin authorization boundary, which is service-wide and is not a per-dataset or per-row ACL.

This is development validation, not production approval. Production still requires a configured
OIDC provider and role mapping, TLS and external secrets at the edge, durable backed-up databases,
auditing, rate limits and the remaining evidence gates documented in the root production-readiness
guide.
