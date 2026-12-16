# IoARRIoT

**English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Nederlands](README.nl.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![GitHub Pages](https://img.shields.io/badge/docs-IoARR-006451)](https://smartappli.github.io/IoARR/)

[IoARR](../../README.md) · [Handbook](https://smartappli.github.io/IoARR/en/) · [Interactive labs](https://smartappli.github.io/IoARR/lab.html#en/34-lag)

A field station sends a temperature, a GPS tracker reports a position and a camera announces a new recording. IoARRIoT checks each message against its schema and processes the stream. It also schedules jobs and keeps the records you need to trace a dataset back to its sources. The examples cover livestock research, precision agriculture and industrial IoT.

## Why Teams Adopt IoARRIoT

Before scaling up, verify a reproducible path from one field source through a defined event contract to one useful output and an operational decision. Possible pilots include livestock telemetry, WildFi decoding, precision farming, industrial security, publishing research datasets, EU data sharing, managed hosting and device or platform integration.

## Fast Adoption Path

1. [Use case catalog](docs/community/use-case-catalog.md) — check fit.
2. [Architecture comparison guide](docs/community/architecture-comparison-guide.md) — compare alternatives.
3. [Quick evaluation path](docs/community/quick-evaluation-path.md) — capture the first event in Kafka.
4. [Internal champion kit](docs/community/internal-champion-kit.md) — present the proposal internally.
5. [Demo pilot playbook](docs/community/demo-pilot-playbook.md) — plan a 30-day trial.
6. [Pilot validation scorecard](docs/community/validation-scorecard.md) — score the results.
7. [Public launch kit](docs/community/public-launch-kit.md) — share approved findings, experiences or integration notes.

## Platform Scope

| Area | Responsibility | Main components |
| --- | --- | --- |
| Ingestion | Secure MQTT ingestion and Kafka routing | VerneMQ, MQTT → Kafka (Rust) |
| Events | Durable transport and schema governance | Kafka KRaft, Apicurio Registry |
| Object storage | Raw and derived media | Local RustFS S3, managed S3 in production |
| Processing | Streams, feature extraction, replay and backfill | Flink Kubernetes Operator, Beam, Airflow |
| SQL | Operational state and connection pooling | TimescaleDB, Patroni, HAProxy, PgBouncer |
| Operations | Monitoring, control and compliance evidence | Prometheus, Grafana, Management Console |

## Website And Adoption

- [Public website](https://smartappli.io/)
- [Website source repository](https://github.com/Smartappli/DEALWebsite)
- [Adoption playbook](docs/community/adoption-playbook.md)
- [Architecture popularity playbook](docs/community/architecture-popularity-playbook.md)
- [GitHub star growth plan](docs/community/github-star-growth-plan.md)
- [Use case catalog](docs/community/use-case-catalog.md)
- [Quick evaluation path](docs/community/quick-evaluation-path.md)
- [Architecture comparison guide](docs/community/architecture-comparison-guide.md)
- [Internal champion kit](docs/community/internal-champion-kit.md)
- [Public launch kit](docs/community/public-launch-kit.md)
- [First GitHub discussion](docs/community/first-github-discussion.md)
- [Adoption funnel](docs/community/adoption-funnel.md)
- [User community launch plan](docs/community/user-community-launch-plan.md)
- [User onboarding guide](docs/community/user-onboarding-guide.md)
- [Community rituals](docs/community/community-rituals.md)
- [User feedback loop](docs/community/user-feedback-loop.md)
- [Developer community playbook](docs/community/developer-community-playbook.md)
- [Contributor onboarding](docs/community/contributor-onboarding.md)
- [Community governance](docs/community/community-governance.md)
- [Seed discussions](docs/community/seed-discussions.md)
- [Demo pilot playbook](docs/community/demo-pilot-playbook.md)
- [Integration partner guide](docs/community/integration-partner-guide.md)
- [Pilot validation scorecard](docs/community/validation-scorecard.md)
- [Adopter story template](docs/community/adopter-story-template.md)
- [Community discussions](https://github.com/Smartappli/IoARR/discussions)
- [Roadmap](ROADMAP.md)
- [Support policy](SUPPORT.md)
- [Public references](ADOPTERS.md)

Run the local smoke test before the 30-day pilot. Focus on one source and one result, then apply the production safeguards. Ask questions in GitHub Discussions, reserve issues for confirmed bugs or defined changes and share pilot feedback using the template. Turn recurring questions into documentation or tests.

## Architecture

```mermaid
flowchart LR
  Device["IoT devices"] --> MQTT["MQTT broker"]
  Media["Media producers"] --> S3["S3-compatible object storage"]
  MQTT --> Bridge["MQTT-Kafka bridge"]
  Bridge --> Kafka[(Kafka)]
  S3 --> Kafka
  Registry[Apicurio Registry] -. "Schema governance" .-> Kafka
  Kafka --> Flink["Job managed by Flink Operator"]
  Flink --> Derived[(features.events / state.latest)]
  Kafka --> Beam["Beam pipelines"]
  Airflow["Airflow orchestration"] --> S3
  Airflow --> Kafka
  Kafka --> State[("TimescaleDB and downstream stores")]
  Prometheus[Prometheus] --> Grafana[Grafana]
  Console["Management console"] --> Airflow
  Console --> Registry
  Console --> Flink
```

### Production architecture principles

- Kubernetes is the primary production target. Docker Swarm supports simpler deployments and smoke tests.
- Externalize stateful services unless a dedicated operator manages them.
- Kafka `SASL_SSL`, MQTT TLS, S3 TLS, private PostgreSQL and Redis connections.
- Kubernetes — default-deny network policies, Pod Security `restricted`, immutable image tags, readiness and liveness probes, HPA, PDB, topology spread constraints.
- Inject secrets through a secret manager, External Secrets Operator or an equivalent external mechanism.
- Flink owns production state. The stateless Rust normalizer requires explicit selection.
- Production images use keyless signatures. An optional admission policy verifies the protected workflow identity.

## Repository Layout

| Directory | Contents |
| --- | --- |
| [`.github/workflows/`](.github/workflows/) | CI, scans, builds and deployment checks |
| [`airflow/dags/`](airflow/dags/) | Airflow DAGs |
| [`apicurio/bootstrap/`](apicurio/bootstrap/) | Initial registry schemas |
| [`ioarriot_contracts/`](ioarriot_contracts/) | Python event helpers for tests and pipelines |
| [`deploy/kubernetes/base/`](deploy/kubernetes/base/) | Base Kubernetes manifests |
| [`deploy/kubernetes/processing/`](deploy/kubernetes/processing/) | Flink or Rust, mutually exclusive |
| [`deploy/kubernetes/overlays/production/`](deploy/kubernetes/overlays/production/) | Production Kustomize overlay |
| [`deploy/swarm/`](deploy/swarm/) | Swarm runtime and smoke tests |
| [`docs/`](docs/) | Architecture, compliance and runbooks |
| [`flink/jobs/`](flink/jobs/) | PyFlink streaming jobs |
| [`management-console/`](management-console/) | Internal console |
| [`mqtt-kafka-bridge/`](mqtt-kafka-bridge/) | Rust bridge from MQTT to Kafka |
| [`stream-normalizer/`](stream-normalizer/) | Lightweight Rust normalizer between Kafka topics |
| [`ioarriot-event-contracts/`](ioarriot-event-contracts/) | Shared Rust contracts and validators |
| [`wildfi-decoder-runner/`](wildfi-decoder-runner/) | Rust launcher for the WildFi Java decoder |
| [`pipelines/`](pipelines/) | Replay and historical imports |
| [`scripts/`](scripts/) | Setup and smoke tests |
| [`tests/`](tests/) | Unit, integration and deployment tests |
| [`wildfi-decoder/`](wildfi-decoder/) | Offline binary decoder image |

## Event Topics

| Topic | Purpose |
| --- | --- |
| `raw.sensor` | Telemetry and decoded WildFi measurements |
| `raw.gps` | GPS / GNSS |
| `raw.image2d.meta`, `raw.image3d.meta` | 2D and 3D image metadata |
| `raw.video2d.meta`, `raw.video3d.meta` | 2D and 3D video metadata |
| `media.object.events` | Object storage notifications |
| `features.events` | Derived features |
| `state.latest` | Latest state after compaction |
| `dlq.events` | Invalid or unroutable events |

Governance, security, resilience and compliance topics (Data Act, DGA) — [`docker-compose.yml`](docker-compose.yml), [`apicurio/bootstrap/`](apicurio/bootstrap/), [runbook](docs/runbooks/security-resilience-compliance.md).

Provider-independent production topics and principals — [`deploy/kafka/topics.yaml`](deploy/kafka/topics.yaml).

## Local Development

### Prerequisites

- Docker Engine + Compose v2
- Python 3.12+ (`uv`) — local tests and reproducible tooling
- Rust — native MQTT-Kafka bridge checks
- `kubectl` — render Kubernetes overlays

### Configure local secrets

Work in `components/IoARRIoT`. Copy the template only if `.env` is missing.

```bash
test -f .env || cp .env.example .env
mkdir -p secrets
```

Populate the files listed in the runbooks and `.env.example`. Never commit secrets. These files are excluded by `.gitignore`, `.dockerignore` (`.env`, `secrets/`).

### Start the development stack

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml up -d --build
```

For stateless Kafka-to-Kafka processing, select the Rust normalizer profile as an alternative to the minimal PyFlink job. Run both against `features.events` and `state.latest` only for a deliberate comparison.

```bash
docker compose --profile rust-normalizer -f docker-compose.yml up -d --build stream-normalizer
```

| Service | Development address |
|---|---|
| Airflow | `http://localhost:8088` |
| Flink | `http://localhost:8081` |
| Apicurio Registry | `http://localhost:8082/apis/registry/v3` |
| Management Console | `http://localhost:8090` |
| Grafana | `http://localhost:3000` |
| Prometheus | `http://localhost:9090` |
| RustFS S3 | `http://127.0.0.1:9000` |
| RustFS Console | `http://127.0.0.1:9001` |

### Local object storage

In `.env`, generate distinct values for `RUSTFS_ACCESS_KEY` and `RUSTFS_SECRET_KEY` by running `openssl rand -hex 16` twice. Compose mounts the keys as secrets for RustFS, the bucket initializer and Flink. Airflow and Beam read the same credentials from AWS SDK environment variables.

Four RustFS nodes have separate Docker volumes on one host. HAProxy routes path-style S3 requests to healthy nodes. Development binds the API and the first console to loopback. Kubernetes and Swarm use external S3.

- S3 — `http://rustfs:9000` (`us-east-1`)
- Caddy — `https://storage.<STORAGE_BASE_DOMAIN>` (ECDSA P-384 for new certificates)
- Prometheus → HAProxy — `rustfs:8405/metrics`
- **RustFS S3 Storage** — node readiness and S3 traffic

`rustfs-init` creates six versioned media buckets plus `flink-checkpoints`, `flink-savepoints`.

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml up -d --wait rustfs
docker compose -f docker-compose.yml -f docker-compose.dev.yml run --rm --no-deps rustfs-init
```

`bash scripts/smoke-rustfs.sh` checks initialization and retrieves two versions of an object in a temporary isolated Compose project that it removes afterward.

### Local database cluster

All three Patroni nodes use PostgreSQL 19.0 + PostGIS 3.7. TimescaleDB 2.33.0-dev — [pinned main commit](https://github.com/timescale/timescaledb/commit/dc8715d7935b10f9dd552bc48757a0d93b2113e6).

This development build awaits official PostgreSQL 19 support. The Dockerfile checks the source archive against SHA-256. Update the commit and checksum together.

Debezium publishes `public` and `_timescaledb_internal`. It snapshots the application tables in `public` and streams subsequent writes from chunks to `appdb.public.<hypertable>`. Debezium 3.6.4 queries catalog columns removed in TimescaleDB 2.29, so the local Connect image rebuilds its reader against `timescaledb_information.chunks`.

```bash
docker compose up -d --build --wait haproxy
docker compose exec -T pg1 patronictl -c /home/postgres/postgres.yml list
docker compose exec -T pg1 psql -U postgres -d appdb -c 'SELECT version()' -c '\dx'
```

### Flink

After dependency changes, run `docker compose build flink-jobmanager`. The image includes PyFlink 2.2.2, the Kafka connector, a JVM serializer for entity keys and JSON values on `state.latest` and the Prometheus reporter. Enable only the S3 filesystem in `ENABLE_BUILT_IN_PLUGINS`.

### End-to-end smoke test

```bash
bash scripts/smoke-e2e.sh
```

The test starts the core services, submits the minimal Flink job, publishes MQTT samples, checks Kafka topics and Apicurio artifacts and captures diagnostics on failure.

## Production Deployment

### Kubernetes

[`deploy/kubernetes/overlays/production`](deploy/kubernetes/overlays/production/)

1. Replace every `sha-REPLACE_WITH_RELEASE_SHA` tag with an immutable release SHA tag.
2. Replace example service addresses in `runtime-config.production.example.env`.
3. Supply `ioarriot-secrets` through a secret manager or External Secrets Operator.
4. Restrict NetworkPolicy `ipBlock` to the private CIDRs of actual dependencies.
5. Check for metrics-server or another HPA metrics provider.

```bash
kubectl kustomize deploy/kubernetes/overlays/production >/tmp/ioarriot-production.yaml
```

After local rendering, apply through GitOps or the deployment pipeline once all placeholders are gone.

### Docker Swarm

[`deploy/swarm/ioarriot-stack.yml`](deploy/swarm/ioarriot-stack.yml) requires external services (Kafka, MQTT, S3, PostgreSQL, Redis). First create the [Swarm secrets](deploy/swarm/README.md).

```bash
docker stack config -c deploy/swarm/ioarriot-stack.yml
docker stack deploy -c deploy/swarm/ioarriot-stack.yml ioarriot
```

## Runtime Security

- Kafka `SASL_SSL` + SCRAM, MQTT TLS (default port `8883`).
- Require a bearer token in the console for `/api/*` and every write.
- Enforce `restricted` Pod Security in production and CI smoke namespaces. Deny network traffic by default.
- Reject mutable tags and placeholders in CI. Set container resources and probes, drop Linux capabilities and disable service account token automounting.

### Delivery and duplicate handling

Delivery is at least once. The Rust bridge acknowledges MQTT QoS 1 only after Kafka confirms delivery. The normalizer commits source offsets after both derived records are acknowledged. Idempotent Kafka producers protect against internal retries. Consumers must still handle a crash between downstream delivery and source acknowledgment.

Include a stable source identifier (`event_id`, `message_id`, `measurement_id`, `sequence`, `counter`).

The bridge hashes this identity into a 64-character ID that stays the same on redelivery. Without it, every delivery gets a new ID. This can retain duplicates but preserves genuine repeated readings with identical payloads.

### `/metrics`

The bridge reports readiness, MQTT deliveries, durable transfers, DLQ records, loop errors and Kafka acknowledgment latency. Readiness requires a SUBACK granting QoS 1 for every subscription and a successful Kafka metadata check. An ACL denial or QoS downgrade fails the loop.

- Kafka — check every 15 s, timeout 5 s even when idle.
- Queue admission ≤ 5 s · broker delivery ≤ 30 s.
- `received_total` counts redeliveries and resets on restart. The counter ratio cannot measure unique events over 30 days.
- IoARR Kubernetes — `PodMonitor` · [Measurement limits](../../docs/slo.md).

## Testing And Quality Gates

```bash
uv run python -m unittest discover -s tests/unit -p "test_*.py" -v
cargo fmt --check --all
cargo clippy --workspace --locked -- -D warnings
cargo test --workspace --locked
uv run python -m unittest -v tests/integration/test_platform_integration.py
uv run --with PyYAML python -m unittest -v tests/deployment/test_deployment_readiness.py
uv run python -m unittest -v tests/test_application_smoke.py
```

Additional component workflows cover the following checks.

- Pre-commit — YAML, JSON, Ruff, Mypy, djLint.
- CodeQL, Bandit, OSSAR, OSV Scanner, SonarQube, coverage upload to Codacy.
- Image builds with SBOM and provenance attestations.
- Kubernetes rendering and server-side dry run, Swarm rendering and smoke tests, bridge deployment in kind.

## Operations And Runbooks

- [Operations](docs/runbooks/operations.md)
- [Backup and restore](docs/runbooks/backup-restore.md)
- [Security hardening](docs/runbooks/security-hardening.md)
- [Security, resilience and compliance](docs/runbooks/security-resilience-compliance.md)
- [WildFi ingestion](docs/runbooks/wildfi-ingestion.md)
- [Data Governance Act](docs/runbooks/data-governance-act.md)
- [Data Act](docs/runbooks/data-act.md)
- [Dataset catalog and DMP](docs/runbooks/data-management-plan.md)
- [Zenodo export](docs/runbooks/zenodo-export.md)
- [OpenAIRE export](docs/runbooks/openaire-export.md)

The GitHub Wiki contains the production architecture handbook, deployment guide, configuration reference, runbooks, scaling model and security checklist. See the [versioned wiki sources](docs/wiki/).

## WildFi Support

- MQTT — `$share/ingestors/wildfi/#`
- GPS / GNSS → `raw.gps`
- IMU, environment, proximity, movement, metadata → `raw.sensor`
- `wildfi-decoder` — offline binary decoding with a Rust runner and a pinned Java decoder.

[WildFi](docs/runbooks/wildfi-ingestion.md) · [`wildfi-decoder-config.yaml`](deploy/kubernetes/overlays/production/wildfi-decoder-config.yaml) · [`wildfi-decoder-job.yaml`](deploy/kubernetes/overlays/production/wildfi-decoder-job.yaml)

## Contribution Workflow

Before opening a pull request, read [CONTRIBUTING.md](CONTRIBUTING.md).

[Contributor onboarding](docs/community/contributor-onboarding.md) · [Developer community playbook](docs/community/developer-community-playbook.md) · [Community governance](docs/community/community-governance.md)

1. Include tests with your changes and run the checks above.
2. When deployment files change, render Kubernetes and Swarm manifests without production placeholders.
3. Update the README, wiki, runbooks and community guides for user-visible changes. Write a focused commit and push to GitHub.

[Code of conduct](CODE_OF_CONDUCT.md) · [Report security issues privately](SECURITY.md)

## License

[LICENSE](LICENSE)
