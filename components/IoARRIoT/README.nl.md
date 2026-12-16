# IoARRIoT

[English](README.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Nederlands** · [Español](README.es.md) · [Português](README.pt.md)

[![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![GitHub Pages](https://img.shields.io/badge/docs-IoARR-006451)](https://smartappli.github.io/IoARR/)

[IoARR](../../README.nl.md) · [Handleiding](https://smartappli.github.io/IoARR/nl/) · [Interactieve practica](https://smartappli.github.io/IoARR/lab.html#nl/34-lag)

Een meetstation stuurt de temperatuur door, een gps-tracker meldt zijn positie en een camera meldt een nieuwe opname. IoARRIoT toetst elk bericht aan het bijbehorende schema en verwerkt de gegevensstroom. Het plant ook taken en houdt bij uit welke bronnen een dataset afkomstig is. De voorbeelden komen uit het veehouderijonderzoek, de precisielandbouw en het industriële IoT.

## Waarom teams IoARRIoT gebruiken

Controleer vóór het opschalen of één veldbron via een gebeurteniscontract een reproduceerbaar resultaat voor een operationele beslissing oplevert. Denk aan diertelemetrie, WildFi-decodering, precisielandbouw, industriële beveiliging, publicatie van onderzoeksgegevens, gegevensdeling in de EU, beheerde hosting en koppeling van apparaten of platformen.

## Snel aan de slag

1. [Praktijkvoorbeelden](docs/community/use-case-catalog.md) — geschiktheid beoordelen.
2. [Architecturen vergelijken](docs/community/architecture-comparison-guide.md) — alternatieven vergelijken.
3. [Snelle evaluatie](docs/community/quick-evaluation-path.md) — de eerste gebeurtenis in Kafka vastleggen.
4. [Materiaal voor de interne trekker](docs/community/internal-champion-kit.md) — het voorstel intern presenteren.
5. [Gids voor het proefproject](docs/community/demo-pilot-playbook.md) — een proef van 30 dagen plannen.
6. [Beoordelingsformulier voor het proefproject](docs/community/validation-scorecard.md) — resultaten beoordelen.
7. [Materiaal voor de lancering](docs/community/public-launch-kit.md) — goedgekeurde bevindingen, ervaringen of integratienotities delen.

## Onderdelen van het platform

| Domein | Taak | Hoofdcomponenten |
| --- | --- | --- |
| Invoer | Veilige MQTT-invoer en Kafka-routering | VerneMQ, MQTT → Kafka (Rust) |
| Gebeurtenissen | Duurzame overdracht en schemabeheer | Kafka KRaft, Apicurio Registry |
| Objectopslag | Ruwe en afgeleide media | Lokaal RustFS S3, beheerde S3 in productie |
| Verwerking | Gegevensstromen, kenmerkextractie, opnieuw afspelen en aanvullen | Flink Kubernetes Operator, Beam, Airflow |
| SQL | Operationele toestand en verbindingspool | TimescaleDB, Patroni, HAProxy, PgBouncer |
| Beheer | Monitoring, beheer en bewijs van naleving | Prometheus, Grafana, Management Console |

## Website en invoering

- [Publieke website](https://smartappli.io/)
- [Broncode van de website](https://github.com/Smartappli/DEALWebsite)
- [Gids voor invoering](docs/community/adoption-playbook.md)
- [De architectuur bekendmaken](docs/community/architecture-popularity-playbook.md)
- [Meer sterren op GitHub](docs/community/github-star-growth-plan.md)
- [Praktijkvoorbeelden](docs/community/use-case-catalog.md)
- [Snelle evaluatie](docs/community/quick-evaluation-path.md)
- [Architecturen vergelijken](docs/community/architecture-comparison-guide.md)
- [Materiaal voor de interne trekker](docs/community/internal-champion-kit.md)
- [Materiaal voor de lancering](docs/community/public-launch-kit.md)
- [Eerste GitHub-discussie](docs/community/first-github-discussion.md)
- [Invoeringsfasen](docs/community/adoption-funnel.md)
- [De gebruikersgemeenschap opstarten](docs/community/user-community-launch-plan.md)
- [Aan de slag voor gebruikers](docs/community/user-onboarding-guide.md)
- [Vaste bijeenkomsten](docs/community/community-rituals.md)
- [Gebruikersfeedback opvolgen](docs/community/user-feedback-loop.md)
- [Gids voor de ontwikkelaarsgemeenschap](docs/community/developer-community-playbook.md)
- [Aan de slag als bijdrager](docs/community/contributor-onboarding.md)
- [Bestuur van de gemeenschap](docs/community/community-governance.md)
- [Gespreksstarters](docs/community/seed-discussions.md)
- [Gids voor het proefproject](docs/community/demo-pilot-playbook.md)
- [Gids voor integratiepartners](docs/community/integration-partner-guide.md)
- [Beoordelingsformulier voor het proefproject](docs/community/validation-scorecard.md)
- [Sjabloon voor praktijkervaringen](docs/community/adopter-story-template.md)
- [Discussies in de gemeenschap](https://github.com/Smartappli/IoARR/discussions)
- [Ontwikkelplan](ROADMAP.md)
- [Ondersteuningsbeleid](SUPPORT.md)
- [Openbare referenties](ADOPTERS.md)

Voer vóór de proef van 30 dagen de lokale rooktest uit. Kies één bron en één resultaat en pas daarna de productiebeveiliging toe. Stel vragen in GitHub Discussions, gebruik issues voor bevestigde fouten of concrete wijzigingen en deel feedback met het sjabloon. Verwerk terugkerende vragen in documentatie of tests.

## Architectuur

```mermaid
flowchart LR
  Device["IoT-apparaten"] --> MQTT["MQTT-broker"]
  Media["Mediabronnen"] --> S3["S3-compatibele objectopslag"]
  MQTT --> Bridge["MQTT-Kafka-brug"]
  Bridge --> Kafka[(Kafka)]
  S3 --> Kafka
  Registry[Apicurio Registry] -. "Schemabeheer" .-> Kafka
  Kafka --> Flink["Taak onder Flink Operator"]
  Flink --> Derived[(features.events / state.latest)]
  Kafka --> Beam["Beam-pijplijnen"]
  Airflow["Airflow-orkestratie"] --> S3
  Airflow --> Kafka
  Kafka --> State[("TimescaleDB en achterliggende opslag")]
  Prometheus[Prometheus] --> Grafana[Grafana]
  Console["Beheerconsole"] --> Airflow
  Console --> Registry
  Console --> Flink
```

### Uitgangspunten voor productie

- Kubernetes is het belangrijkste productieplatform. Docker Swarm ondersteunt eenvoudigere implementaties en rooktests.
- Plaats diensten met toestand extern tenzij een specifieke operator ze beheert.
- Kafka `SASL_SSL`, MQTT TLS, S3 TLS, privéverbindingen met PostgreSQL en Redis.
- Kubernetes — netwerkbeleid dat standaard alles blokkeert, Pod Security `restricted`, onveranderlijke imagetags, controles op gereedheid en werking, HPA, PDB, topologische spreiding.
- Lever geheimen via een geheimenbeheerder, External Secrets Operator of een gelijkwaardig extern systeem.
- Flink beheert de productietoestand. Kies de toestandsloze Rust-normalisator expliciet.
- Productie-images gebruiken sleutelloze ondertekening. Een optionele toelatingsregel controleert de identiteit van de beveiligde workflow.

## Mappenstructuur

| Map | Inhoud |
| --- | --- |
| [`.github/workflows/`](.github/workflows/) | CI, scans, builds en implementatiecontroles |
| [`airflow/dags/`](airflow/dags/) | Airflow-DAG’s |
| [`apicurio/bootstrap/`](apicurio/bootstrap/) | Beginschema’s voor het register |
| [`ioarriot_contracts/`](ioarriot_contracts/) | Python-hulpfuncties voor tests en verwerking |
| [`deploy/kubernetes/base/`](deploy/kubernetes/base/) | Kubernetes-basismanifesten |
| [`deploy/kubernetes/processing/`](deploy/kubernetes/processing/) | Flink of Rust, nooit beide |
| [`deploy/kubernetes/overlays/production/`](deploy/kubernetes/overlays/production/) | Kustomize-overlay voor productie |
| [`deploy/swarm/`](deploy/swarm/) | Swarm-omgeving en rooktests |
| [`docs/`](docs/) | Architectuur, naleving en draaiboeken |
| [`flink/jobs/`](flink/jobs/) | PyFlink-streamtaken |
| [`management-console/`](management-console/) | Interne console |
| [`mqtt-kafka-bridge/`](mqtt-kafka-bridge/) | Rust-brug van MQTT naar Kafka |
| [`stream-normalizer/`](stream-normalizer/) | Lichte Rust-normalisator tussen Kafka-topics |
| [`ioarriot-event-contracts/`](ioarriot-event-contracts/) | Gedeelde Rust-contracten en validators |
| [`wildfi-decoder-runner/`](wildfi-decoder-runner/) | Rust-starter voor de WildFi-decoder in Java |
| [`pipelines/`](pipelines/) | Herhaling en historische invoer |
| [`scripts/`](scripts/) | Installatie en rooktests |
| [`tests/`](tests/) | Unit-, integratie- en implementatietests |
| [`wildfi-decoder/`](wildfi-decoder/) | Image voor offline binaire decodering |

## Gebeurtenistopics

| Topic | Doel |
| --- | --- |
| `raw.sensor` | Telemetrie en gedecodeerde WildFi-metingen |
| `raw.gps` | GPS / GNSS |
| `raw.image2d.meta`, `raw.image3d.meta` | Metadata van 2D- en 3D-afbeeldingen |
| `raw.video2d.meta`, `raw.video3d.meta` | Metadata van 2D- en 3D-video’s |
| `media.object.events` | Meldingen van de objectopslag |
| `features.events` | Afgeleide kenmerken |
| `state.latest` | Laatste toestand na compactie |
| `dlq.events` | Ongeldige of niet-routeerbare gebeurtenissen |

Topics voor beheer, beveiliging, veerkracht en naleving (Data Act, DGA) — [`docker-compose.yml`](docker-compose.yml), [`apicurio/bootstrap/`](apicurio/bootstrap/), [draaiboek](docs/runbooks/security-resilience-compliance.md).

Leveranciersonafhankelijke productietopics en identiteiten — [`deploy/kafka/topics.yaml`](deploy/kafka/topics.yaml).

## Lokale ontwikkeling

### Vereisten

- Docker Engine + Compose v2
- Python 3.12+ (`uv`) — lokale tests en reproduceerbare hulpmiddelen
- Rust — lokale controles van de MQTT-Kafka-brug
- `kubectl` — Kubernetes-overlays genereren

### Lokale geheimen instellen

Werk in `components/IoARRIoT`. Kopieer het voorbeeld alleen als `.env` ontbreekt.

```bash
test -f .env || cp .env.example .env
mkdir -p secrets
```

Vul de bestanden uit de draaiboeken en `.env.example` in. Zet nooit geheimen in Git. De uitsluitingen staan in `.gitignore`, `.dockerignore` (`.env`, `secrets/`).

### De ontwikkelomgeving starten

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml up -d --build
```

Kies voor toestandsloze verwerking tussen Kafka-topics het Rust-profiel als alternatief voor de minimale PyFlink-taak. Laat beide alleen tegelijk op `features.events` en `state.latest` werken als je ze bewust vergelijkt.

```bash
docker compose --profile rust-normalizer -f docker-compose.yml up -d --build stream-normalizer
```

| Dienst | Ontwikkeladres |
|---|---|
| Airflow | `http://localhost:8088` |
| Flink | `http://localhost:8081` |
| Apicurio Registry | `http://localhost:8082/apis/registry/v3` |
| Management Console | `http://localhost:8090` |
| Grafana | `http://localhost:3000` |
| Prometheus | `http://localhost:9090` |
| RustFS S3 | `http://127.0.0.1:9000` |
| RustFS Console | `http://127.0.0.1:9001` |

### Lokale objectopslag

Maak in `.env` verschillende waarden voor `RUSTFS_ACCESS_KEY` en `RUSTFS_SECRET_KEY` door `openssl rand -hex 16` tweemaal uit te voeren. Compose koppelt de sleutels als geheimen voor RustFS, de bucketinitialisatie en Flink. Airflow en Beam lezen ze uit de omgevingsvariabelen van de AWS SDK.

Vier RustFS-nodes hebben elk een Docker-volume op dezelfde host. HAProxy stuurt padgebaseerde S3-aanvragen naar gezonde nodes. Tijdens ontwikkeling luisteren de API en de eerste console op het loopbackadres. Kubernetes en Swarm gebruiken externe S3-opslag.

- S3 — `http://rustfs:9000` (`us-east-1`)
- Caddy — `https://storage.<STORAGE_BASE_DOMAIN>` (ECDSA P-384 voor nieuwe certificaten)
- Prometheus → HAProxy — `rustfs:8405/metrics`
- **RustFS S3 Storage** — beschikbaarheid van nodes en S3-verkeer

`rustfs-init` maakt zes mediabuckets met versiebeheer aan, plus `flink-checkpoints`, `flink-savepoints`.

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml up -d --wait rustfs
docker compose -f docker-compose.yml -f docker-compose.dev.yml run --rm --no-deps rustfs-init
```

`bash scripts/smoke-rustfs.sh` controleert de initialisatie en haalt twee objectversies op in een apart Compose-project dat daarna wordt verwijderd.

### Lokaal databasecluster

De drie Patroni-nodes gebruiken PostgreSQL 19.0 + PostGIS 3.7. TimescaleDB 2.33.0-dev — [vastgelegde commit uit main](https://github.com/timescale/timescaledb/commit/dc8715d7935b10f9dd552bc48757a0d93b2113e6).

Deze ontwikkelversie loopt vooruit op officiële ondersteuning voor PostgreSQL 19. De Dockerfile controleert het bronarchief met SHA-256. Werk de commit en de controlesom samen bij.

Debezium publiceert `public` en `_timescaledb_internal`. Het maakt een momentopname van de applicatietabellen in `public` en stuurt latere schrijfacties uit de chunks naar `appdb.public.<hypertable>`. Debezium 3.6.4 vraagt kolommen op die in TimescaleDB 2.29 zijn verwijderd. De lokale Connect-image bouwt de lezer daarom opnieuw voor `timescaledb_information.chunks`.

```bash
docker compose up -d --build --wait haproxy
docker compose exec -T pg1 patronictl -c /home/postgres/postgres.yml list
docker compose exec -T pg1 psql -U postgres -d appdb -c 'SELECT version()' -c '\dx'
```

### Flink

Voer na wijzigingen aan afhankelijkheden `docker compose build flink-jobmanager` uit. De image bevat PyFlink 2.2.2, de Kafka-connector, een JVM-serializer voor entiteitssleutels en JSON-waarden in `state.latest` en de Prometheus-reporter. Activeer in `ENABLE_BUILT_IN_PLUGINS` alleen het S3-bestandssysteem.

### End-to-endtest

```bash
bash scripts/smoke-e2e.sh
```

De test start de kerndiensten, dient de minimale Flink-taak in, publiceert MQTT-voorbeelden, controleert Kafka-topics en Apicurio-artefacten en verzamelt bij fouten diagnosegegevens.

## Implementatie in productie

### Kubernetes

[`deploy/kubernetes/overlays/production`](deploy/kubernetes/overlays/production/)

1. Vervang elke tag `sha-REPLACE_WITH_RELEASE_SHA` door een onveranderlijke SHA-tag van de release.
2. Vervang de voorbeeldadressen in `runtime-config.production.example.env`.
3. Lever `ioarriot-secrets` via een geheimenbeheerder of External Secrets Operator.
4. Beperk `ipBlock` in NetworkPolicy tot de private CIDR-bereiken van de werkelijke afhankelijkheden.
5. Controleer of metrics-server of een andere bron voor HPA-meetwaarden is geïnstalleerd.

```bash
kubectl kustomize deploy/kubernetes/overlays/production >/tmp/ioarriot-production.yaml
```

Pas de lokaal gegenereerde manifesten via GitOps of de implementatiepijplijn toe zodra alle tijdelijke waarden zijn vervangen.

### Docker Swarm

[`deploy/swarm/ioarriot-stack.yml`](deploy/swarm/ioarriot-stack.yml) vereist externe diensten (Kafka, MQTT, S3, PostgreSQL, Redis). Maak eerst de [Swarm-geheimen](deploy/swarm/README.md) aan.

```bash
docker stack config -c deploy/swarm/ioarriot-stack.yml
docker stack deploy -c deploy/swarm/ioarriot-stack.yml ioarriot
```

## Beveiliging tijdens gebruik

- Kafka `SASL_SSL` + SCRAM, MQTT TLS (standaardpoort `8883`).
- Vereis een bearertoken in de console voor `/api/*` en alle schrijfacties.
- Gebruik Pod Security `restricted` in productie- en CI-testnaamruimten. Blokkeer standaard het netwerkverkeer.
- Weiger veranderlijke tags en tijdelijke waarden in CI. Stel resources en controles in, verwijder Linux-capabilities en schakel automatisch koppelen van serviceaccounttokens uit.

### Aflevering en duplicaten

Aflevering gebeurt minstens één keer. De Rust-brug bevestigt MQTT QoS 1 pas na bevestiging door Kafka. De normalisator legt de bronoffsets vast na bevestiging van beide afgeleide records. Idempotente Kafka-producenten voorkomen duplicaten bij interne herhalingen. Consumers moeten duplicaten na een storing tussen aflevering en bevestiging aan de bron blijven verwerken.

Gebruik een stabiele bronidentificatie (`event_id`, `message_id`, `measurement_id`, `sequence`, `counter`).

De brug berekent een hash van 64 tekens die bij herlevering gelijk blijft. Zonder bronidentificatie krijgt elke levering een nieuwe ID. Dat kan duplicaten opleveren, maar behoudt echte herhaalde metingen met dezelfde inhoud.

### `/metrics`

De brug meldt gereedheid, MQTT-leveringen, duurzame overdrachten, DLQ-records, lusfouten en bevestigingslatentie in Kafka. Gereedheid vereist SUBACK met QoS 1 voor elk abonnement en een geslaagde controle van Kafka-metadata. Bij ACL-weigering of verlaging van QoS mislukt de lus.

- Kafka — controle elke 15 s met een limiet van 5 s, ook zonder verkeer.
- Opname in de wachtrij ≤ 5 s · levering aan de broker ≤ 30 s.
- `received_total` telt herleveringen en begint opnieuw bij een herstart. De tellerverhouding meet geen unieke gebeurtenissen over 30 dagen.
- IoARR Kubernetes — `PodMonitor` · [Meetgrenzen](../../docs/slo.md).

## Tests en kwaliteitscontroles

```bash
uv run python -m unittest discover -s tests/unit -p "test_*.py" -v
cargo fmt --check --all
cargo clippy --workspace --locked -- -D warnings
cargo test --workspace --locked
uv run python -m unittest -v tests/integration/test_platform_integration.py
uv run --with PyYAML python -m unittest -v tests/deployment/test_deployment_readiness.py
uv run python -m unittest -v tests/test_application_smoke.py
```

De workflows van het onderdeel bevatten ook deze controles.

- Pre-commit — YAML, JSON, Ruff, Mypy, djLint.
- CodeQL, Bandit, OSSAR, OSV Scanner, SonarQube, dekkingsrapport naar Codacy.
- Images bouwen met SBOM en herkomstbewijzen.
- Kubernetes-manifesten en simulatie op de server, Swarm-manifesten en rooktests, brugtest in kind.

## Beheer en draaiboeken

- [Beheer](docs/runbooks/operations.md)
- [Back-up en herstel](docs/runbooks/backup-restore.md)
- [Beveiliging versterken](docs/runbooks/security-hardening.md)
- [Beveiliging, veerkracht en naleving](docs/runbooks/security-resilience-compliance.md)
- [WildFi-invoer](docs/runbooks/wildfi-ingestion.md)
- [Datagovernanceverordening](docs/runbooks/data-governance-act.md)
- [Dataverordening](docs/runbooks/data-act.md)
- [Datacatalogus en databeheerplan](docs/runbooks/data-management-plan.md)
- [Export naar Zenodo](docs/runbooks/zenodo-export.md)
- [Export naar OpenAIRE](docs/runbooks/openaire-export.md)

De [wiki onder versiebeheer](docs/wiki/) beschrijft de productiearchitectuur, implementatie, configuratie, procedures, schaalbaarheid en beveiligingscontroles.

## WildFi-ondersteuning

- MQTT — `$share/ingestors/wildfi/#`
- GPS / GNSS → `raw.gps`
- IMU, omgeving, nabijheid, beweging, metadata → `raw.sensor`
- `wildfi-decoder` — offline binaire decodering met een Rust-starter en een vaste Java-decoderversie.

[WildFi](docs/runbooks/wildfi-ingestion.md) · [`wildfi-decoder-config.yaml`](deploy/kubernetes/overlays/production/wildfi-decoder-config.yaml) · [`wildfi-decoder-job.yaml`](deploy/kubernetes/overlays/production/wildfi-decoder-job.yaml)

## Bijdragen

Lees vóór een pull request [CONTRIBUTING.md](CONTRIBUTING.md).

[Aan de slag als bijdrager](docs/community/contributor-onboarding.md) · [Gids voor de ontwikkelaarsgemeenschap](docs/community/developer-community-playbook.md) · [Bestuur van de gemeenschap](docs/community/community-governance.md)

1. Voeg tests toe en voer de bovenstaande controles uit.
2. Genereer na implementatiewijzigingen de Kubernetes- en Swarm-manifesten zonder tijdelijke productiewaarden.
3. Werk bij zichtbare veranderingen de README, wiki, draaiboeken en gidsen bij. Maak een gerichte commit en push naar GitHub.

[Gedragscode](CODE_OF_CONDUCT.md) · [Beveiligingsproblemen vertrouwelijk melden](SECURITY.md)

## Licentie

[LICENSE](LICENSE)
