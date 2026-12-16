# IoARRIoT

[English](README.md) · [Français](README.fr.md) · **Deutsch** · [Nederlands](README.nl.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![GitHub Pages](https://img.shields.io/badge/docs-IoARR-006451)](https://smartappli.github.io/IoARR/)

[IoARR](../../README.de.md) · [Handbuch](https://smartappli.github.io/IoARR/de/) · [Interaktive Übungen](https://smartappli.github.io/IoARR/lab.html#de/34-lag)

Eine Station meldet die Temperatur, ein GPS-Sender übermittelt seine Position und eine Kamera meldet eine neue Aufnahme. IoARRIoT prüft jede Nachricht anhand ihres Schemas und verarbeitet den Datenstrom. Es plant außerdem Aufgaben und hält fest, aus welchen Quellen ein Datensatz stammt. Die Beispiele kommen aus der Tierhaltungsforschung, der Präzisionslandwirtschaft und dem industriellen IoT.

## Warum Teams IoARRIoT einsetzen

Prüfen Sie vor der Skalierung, ob eine Felddatenquelle über einen Ereignisvertrag ein reproduzierbares Ergebnis für eine Betriebsentscheidung liefert. Pilotprojekte können Tiertelemetrie, WildFi-Dekodierung, Präzisionslandwirtschaft, Industriesicherheit, Veröffentlichung von Forschungsdaten, EU-Datenaustausch, verwaltetes Hosting und Geräte- oder Plattformintegration abdecken.

## Schnelle Einführung

1. [Anwendungsfälle](docs/community/use-case-catalog.md) — Eignung prüfen.
2. [Architekturvergleich](docs/community/architecture-comparison-guide.md) — Alternativen prüfen.
3. [Schnelle Bewertung](docs/community/quick-evaluation-path.md) — erstes Ereignis in Kafka erfassen.
4. [Material für interne Verantwortliche](docs/community/internal-champion-kit.md) — Vorschlag intern vorstellen.
5. [Leitfaden für Pilotprojekte](docs/community/demo-pilot-playbook.md) — einen 30-tägigen Test planen.
6. [Bewertungsbogen für das Pilotprojekt](docs/community/validation-scorecard.md) — Ergebnisse bewerten.
7. [Material zur Veröffentlichung](docs/community/public-launch-kit.md) — freigegebene Ergebnisse, Erfahrungsberichte oder Integrationshinweise teilen.

## Funktionsbereiche

| Bereich | Aufgabe | Hauptkomponenten |
| --- | --- | --- |
| Erfassung | Sichere MQTT-Erfassung und Kafka-Routing | VerneMQ, MQTT → Kafka (Rust) |
| Ereignisse | Zuverlässiger Transport und Schemaverwaltung | Kafka KRaft, Apicurio Registry |
| Objektspeicher | Rohe und abgeleitete Medien | Lokal RustFS S3, in Produktion verwaltetes S3 |
| Verarbeitung | Datenströme, Merkmalsextraktion, Wiederholung und Nachladen | Flink Kubernetes Operator, Beam, Airflow |
| SQL | Betriebszustand und Verbindungspool | TimescaleDB, Patroni, HAProxy, PgBouncer |
| Betrieb | Überwachung, Steuerung und Konformitätsnachweise | Prometheus, Grafana, Management Console |

## Website und Einführung

- [Öffentliche Website](https://smartappli.io/)
- [Quellcode der Website](https://github.com/Smartappli/DEALWebsite)
- [Einführungsleitfaden](docs/community/adoption-playbook.md)
- [Bekanntmachung der Architektur](docs/community/architecture-popularity-playbook.md)
- [Mehr Sterne auf GitHub](docs/community/github-star-growth-plan.md)
- [Anwendungsfälle](docs/community/use-case-catalog.md)
- [Schnelle Bewertung](docs/community/quick-evaluation-path.md)
- [Architekturvergleich](docs/community/architecture-comparison-guide.md)
- [Material für interne Verantwortliche](docs/community/internal-champion-kit.md)
- [Material zur Veröffentlichung](docs/community/public-launch-kit.md)
- [Erste GitHub-Diskussion](docs/community/first-github-discussion.md)
- [Einführungsphasen](docs/community/adoption-funnel.md)
- [Aufbau der Nutzergemeinschaft](docs/community/user-community-launch-plan.md)
- [Einstieg für Anwender](docs/community/user-onboarding-guide.md)
- [Regelmäßige Treffen](docs/community/community-rituals.md)
- [Rückmeldungen auswerten](docs/community/user-feedback-loop.md)
- [Leitfaden für die Entwicklergemeinschaft](docs/community/developer-community-playbook.md)
- [Einstieg für Mitwirkende](docs/community/contributor-onboarding.md)
- [Organisation der Gemeinschaft](docs/community/community-governance.md)
- [Themen für den Einstieg](docs/community/seed-discussions.md)
- [Leitfaden für Pilotprojekte](docs/community/demo-pilot-playbook.md)
- [Leitfaden für Integrationspartner](docs/community/integration-partner-guide.md)
- [Bewertungsbogen für das Pilotprojekt](docs/community/validation-scorecard.md)
- [Vorlage für Erfahrungsberichte](docs/community/adopter-story-template.md)
- [Diskussionen der Gemeinschaft](https://github.com/Smartappli/IoARR/discussions)
- [Fahrplan](ROADMAP.md)
- [Support-Richtlinien](SUPPORT.md)
- [Öffentliche Referenzen](ADOPTERS.md)

Führen Sie vor dem 30-tägigen Pilotprojekt den lokalen Funktionstest aus. Wählen Sie eine Quelle und ein Ergebnis und setzen Sie anschließend die Produktionsvorgaben um. Nutzen Sie GitHub Discussions für Fragen, Issues für bestätigte Fehler oder konkrete Änderungen und die Vorlage für Pilotberichte. Halten Sie häufige Fragen in der Dokumentation oder in Tests fest.

## Architektur

```mermaid
flowchart LR
  Device["IoT-Geräte"] --> MQTT["MQTT-Broker"]
  Media["Medienquellen"] --> S3["S3-kompatibler Objektspeicher"]
  MQTT --> Bridge["MQTT-Kafka-Brücke"]
  Bridge --> Kafka[(Kafka)]
  S3 --> Kafka
  Registry[Apicurio Registry] -. "Schemaverwaltung" .-> Kafka
  Kafka --> Flink["Auftrag unter Flink Operator"]
  Flink --> Derived[(features.events / state.latest)]
  Kafka --> Beam["Beam-Pipelines"]
  Airflow["Airflow-Orchestrierung"] --> S3
  Airflow --> Kafka
  Kafka --> State[("TimescaleDB und nachgelagerte Speicher")]
  Prometheus[Prometheus] --> Grafana[Grafana]
  Console["Verwaltungskonsole"] --> Airflow
  Console --> Registry
  Console --> Flink
```

### Grundsätze für den Produktionsbetrieb

- Kubernetes ist das primäre Produktionsziel. Docker Swarm unterstützt einfachere Bereitstellungen und Funktionstests.
- Lagern Sie zustandsbehaftete Dienste aus, sofern kein eigener Operator sie verwaltet.
- Kafka `SASL_SSL`, MQTT TLS, S3 TLS, private PostgreSQL- und Redis-Verbindungen.
- Kubernetes — standardmäßig sperrende Netzwerkrichtlinien, Pod Security `restricted`, unveränderliche Image-Tags, Bereitschafts- und Lebensprüfungen, HPA, PDB, topologische Verteilung.
- Verwenden Sie eine Geheimnisverwaltung, External Secrets Operator oder ein gleichwertiges externes Verfahren.
- Flink verwaltet den Produktionszustand. Der zustandslose Rust-Normalisierer muss explizit gewählt werden.
- Produktionsimages nutzen schlüssellose Signaturen. Eine optionale Zulassungsregel prüft die Identität des geschützten Workflows.

## Verzeichnisstruktur

| Verzeichnis | Inhalt |
| --- | --- |
| [`.github/workflows/`](.github/workflows/) | CI, Scans, Builds und Bereitstellungsprüfungen |
| [`airflow/dags/`](airflow/dags/) | Airflow-DAGs |
| [`apicurio/bootstrap/`](apicurio/bootstrap/) | Anfängliche Registry-Schemata |
| [`ioarriot_contracts/`](ioarriot_contracts/) | Python-Hilfen für Ereignistests und Pipelines |
| [`deploy/kubernetes/base/`](deploy/kubernetes/base/) | Kubernetes-Basismanifeste |
| [`deploy/kubernetes/processing/`](deploy/kubernetes/processing/) | Entweder Flink oder Rust |
| [`deploy/kubernetes/overlays/production/`](deploy/kubernetes/overlays/production/) | Kustomize-Overlay für Produktion |
| [`deploy/swarm/`](deploy/swarm/) | Swarm-Betrieb und Funktionstests |
| [`docs/`](docs/) | Architektur, Compliance und Betriebshandbücher |
| [`flink/jobs/`](flink/jobs/) | PyFlink-Datenströme |
| [`management-console/`](management-console/) | Interne Konsole |
| [`mqtt-kafka-bridge/`](mqtt-kafka-bridge/) | Rust-Brücke von MQTT zu Kafka |
| [`stream-normalizer/`](stream-normalizer/) | Leichter Rust-Normalisierer zwischen Kafka-Topics |
| [`ioarriot-event-contracts/`](ioarriot-event-contracts/) | Gemeinsame Rust-Verträge und Validatoren |
| [`wildfi-decoder-runner/`](wildfi-decoder-runner/) | Rust-Starter für den WildFi-Java-Dekoder |
| [`pipelines/`](pipelines/) | Wiedergabe und historische Importe |
| [`scripts/`](scripts/) | Einrichtung und Funktionstests |
| [`tests/`](tests/) | Unit-, Integrations- und Bereitstellungstests |
| [`wildfi-decoder/`](wildfi-decoder/) | Image des Offline-Binärdekoders |

## Ereignis-Topics

| Topic | Zweck |
| --- | --- |
| `raw.sensor` | Telemetrie und dekodierte WildFi-Messwerte |
| `raw.gps` | GPS / GNSS |
| `raw.image2d.meta`, `raw.image3d.meta` | Metadaten für 2D- und 3D-Bilder |
| `raw.video2d.meta`, `raw.video3d.meta` | Metadaten für 2D- und 3D-Videos |
| `media.object.events` | Meldungen des Objektspeichers |
| `features.events` | Abgeleitete Merkmale |
| `state.latest` | Letzter Zustand nach Kompaktierung |
| `dlq.events` | Ungültige oder nicht zustellbare Ereignisse |

Topics für Governance, Sicherheit, Resilienz und Compliance (Data Act, DGA) — [`docker-compose.yml`](docker-compose.yml), [`apicurio/bootstrap/`](apicurio/bootstrap/), [Betriebshandbuch](docs/runbooks/security-resilience-compliance.md).

Anbieterunabhängige Produktions-Topics und Identitäten — [`deploy/kafka/topics.yaml`](deploy/kafka/topics.yaml).

## Lokale Entwicklung

### Voraussetzungen

- Docker Engine + Compose v2
- Python 3.12+ (`uv`) — lokale Tests und reproduzierbare Werkzeuge
- Rust — native Tests der MQTT-Kafka-Brücke
- `kubectl` — Kubernetes-Overlays rendern

### Lokale Geheimnisse einrichten

Arbeiten Sie in `components/IoARRIoT`. Kopieren Sie die Vorlage nur, wenn `.env` fehlt.

```bash
test -f .env || cp .env.example .env
mkdir -p secrets
```

Befüllen Sie die in den Anleitungen und `.env.example` genannten Dateien. Speichern Sie keine Geheimnisse in Git. Ausschlüsse stehen in `.gitignore`, `.dockerignore` (`.env`, `secrets/`).

### Entwicklungsumgebung starten

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml up -d --build
```

Wählen Sie für zustandslose Verarbeitung zwischen Kafka-Topics das Rust-Profil als Alternative zum minimalen PyFlink-Job. Nutzen Sie beide gleichzeitig für `features.events` und `state.latest` nur bei einem gezielten Vergleich.

```bash
docker compose --profile rust-normalizer -f docker-compose.yml up -d --build stream-normalizer
```

| Dienst | Entwicklungsadresse |
|---|---|
| Airflow | `http://localhost:8088` |
| Flink | `http://localhost:8081` |
| Apicurio Registry | `http://localhost:8082/apis/registry/v3` |
| Management Console | `http://localhost:8090` |
| Grafana | `http://localhost:3000` |
| Prometheus | `http://localhost:9090` |
| RustFS S3 | `http://127.0.0.1:9000` |
| RustFS Console | `http://127.0.0.1:9001` |

### Lokaler Objektspeicher

Erzeugen Sie in `.env` verschiedene Werte für `RUSTFS_ACCESS_KEY` und `RUSTFS_SECRET_KEY` mit zwei Aufrufen von `openssl rand -hex 16`. Compose bindet die Schlüssel als Secrets für RustFS, die Bucket-Initialisierung und Flink ein. Airflow und Beam lesen sie aus den Umgebungsvariablen des AWS SDK.

Vier RustFS-Knoten nutzen eigene Docker-Volumes auf einem Host. HAProxy verteilt pfadbasierte S3-Anfragen an funktionsfähige Knoten. In der Entwicklung sind API und erste Konsole an die Loopback-Adresse gebunden. Kubernetes und Swarm nutzen externes S3.

- S3 — `http://rustfs:9000` (`us-east-1`)
- Caddy — `https://storage.<STORAGE_BASE_DOMAIN>` (ECDSA P-384 für neue Zertifikate)
- Prometheus → HAProxy — `rustfs:8405/metrics`
- **RustFS S3 Storage** — Knotenbereitschaft und S3-Verkehr

`rustfs-init` erstellt sechs versionierte Medien-Buckets sowie `flink-checkpoints`, `flink-savepoints`.

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml up -d --wait rustfs
docker compose -f docker-compose.yml -f docker-compose.dev.yml run --rm --no-deps rustfs-init
```

`bash scripts/smoke-rustfs.sh` prüft die Initialisierung und ruft zwei Objektversionen in einem isolierten Compose-Projekt ab, das anschließend entfernt wird.

### Lokaler Datenbankcluster

Alle drei Patroni-Knoten nutzen PostgreSQL 19.0 + PostGIS 3.7. TimescaleDB 2.33.0-dev — [festgelegter Commit aus main](https://github.com/timescale/timescaledb/commit/dc8715d7935b10f9dd552bc48757a0d93b2113e6).

Dieser Entwicklungsstand überbrückt die Zeit bis zur offiziellen Unterstützung von PostgreSQL 19. Das Dockerfile prüft das Quellarchiv mit SHA-256. Aktualisieren Sie Commit und Prüfsumme gemeinsam.

Debezium veröffentlicht `public` und `_timescaledb_internal`. Es erstellt einen Snapshot der Anwendungstabellen in `public` und überträgt spätere Schreibvorgänge aus den Chunks nach `appdb.public.<hypertable>`. Debezium 3.6.4 fragt in TimescaleDB 2.29 entfernte Spalten ab. Das lokale Connect-Image baut den Leser daher für `timescaledb_information.chunks` neu.

```bash
docker compose up -d --build --wait haproxy
docker compose exec -T pg1 patronictl -c /home/postgres/postgres.yml list
docker compose exec -T pg1 psql -U postgres -d appdb -c 'SELECT version()' -c '\dx'
```

### Flink

Führen Sie nach Abhängigkeitsänderungen `docker compose build flink-jobmanager` aus. Das Image enthält PyFlink 2.2.2, den Kafka-Connector, einen JVM-Serialisierer für Entitätsschlüssel und JSON-Werte auf `state.latest` und den Prometheus-Reporter. Aktivieren Sie in `ENABLE_BUILT_IN_PLUGINS` nur das S3-Dateisystem.

### Ende-zu-Ende-Funktionstest

```bash
bash scripts/smoke-e2e.sh
```

Der Test startet die Kerndienste, übermittelt den minimalen Flink-Job, veröffentlicht MQTT-Beispiele, prüft Kafka-Topics und Apicurio-Artefakte und sammelt bei Fehlern Diagnosedaten.

## Produktionsbereitstellung

### Kubernetes

[`deploy/kubernetes/overlays/production`](deploy/kubernetes/overlays/production/)

1. Ersetzen Sie jedes Tag `sha-REPLACE_WITH_RELEASE_SHA` durch ein unveränderliches Release-SHA-Tag.
2. Ersetzen Sie die Beispieladressen in `runtime-config.production.example.env`.
3. Stellen Sie `ioarriot-secrets` über die Geheimnisverwaltung oder External Secrets Operator bereit.
4. Begrenzen Sie `ipBlock` der NetworkPolicy auf die privaten CIDR-Bereiche der tatsächlichen Abhängigkeiten.
5. Prüfen Sie, ob metrics-server oder eine andere HPA-Metrikquelle installiert ist.

```bash
kubectl kustomize deploy/kubernetes/overlays/production >/tmp/ioarriot-production.yaml
```

Wenden Sie die lokal erzeugten Manifeste nach Ersetzen aller Platzhalter per GitOps oder Deployment-Pipeline an.

### Docker Swarm

[`deploy/swarm/ioarriot-stack.yml`](deploy/swarm/ioarriot-stack.yml) benötigt externe Dienste (Kafka, MQTT, S3, PostgreSQL, Redis). Erstellen Sie zunächst die [Swarm-Secrets](deploy/swarm/README.md).

```bash
docker stack config -c deploy/swarm/ioarriot-stack.yml
docker stack deploy -c deploy/swarm/ioarriot-stack.yml ioarriot
```

## Sicherheit im Betrieb

- Kafka `SASL_SSL` + SCRAM, MQTT TLS (Standardport `8883`).
- Verlangen Sie in der Konsole ein Bearer-Token für `/api/*` und alle Schreibvorgänge.
- Nutzen Sie Pod Security `restricted` in Produktions- und CI-Test-Namespaces. Sperren Sie Netzwerkverkehr standardmäßig.
- Verwerfen Sie veränderliche Tags und Platzhalter in der CI. Legen Sie Ressourcen und Proben fest, entfernen Sie Linux-Capabilities und deaktivieren Sie das automatische Einbinden von Dienstkonto-Token.

### Zustellung und Duplikate

Die Zustellung erfolgt mindestens einmal. Die Rust-Brücke bestätigt MQTT QoS 1 erst nach der Kafka-Bestätigung. Der Normalisierer schreibt Quelloffsets nach Bestätigung beider abgeleiteten Einträge fest. Idempotente Kafka-Produzenten verhindern Duplikate bei internen Wiederholungen. Consumer müssen weiterhin Duplikate nach einem Ausfall zwischen Zustellung und Quittierung verarbeiten.

Geben Sie eine stabile Quellkennung an (`event_id`, `message_id`, `measurement_id`, `sequence`, `counter`).

Die Brücke berechnet daraus einen 64-stelligen Hash, der bei erneuter Zustellung gleich bleibt. Fehlt die Kennung, erhält jede Zustellung eine neue ID. So bleiben auch echte Wiederholungsmessungen mit gleichem Inhalt erhalten, allerdings sind Duplikate möglich.

### `/metrics`

Die Brücke meldet Bereitschaft, MQTT-Zustellungen, dauerhafte Übertragungen, DLQ-Einträge, Schleifenfehler und Kafka-Bestätigungslatenz. Bereitschaft erfordert SUBACK mit QoS 1 für jedes Abonnement und eine erfolgreiche Prüfung der Kafka-Metadaten. Eine ACL-Ablehnung oder QoS-Herabstufung beendet die Schleife mit Fehler.

- Kafka — Prüfung alle 15 s, Zeitlimit 5 s auch im Leerlauf.
- Aufnahme in die Warteschlange ≤ 5 s · Zustellung an den Broker ≤ 30 s.
- `received_total` zählt erneute Zustellungen und startet nach einem Neustart bei null. Das Zählerverhältnis misst keine eindeutigen Ereignisse über 30 Tage.
- IoARR Kubernetes — `PodMonitor` · [Messgrenzen](../../docs/slo.md).

## Tests und Qualitätsprüfungen

```bash
uv run python -m unittest discover -s tests/unit -p "test_*.py" -v
cargo fmt --check --all
cargo clippy --workspace --locked -- -D warnings
cargo test --workspace --locked
uv run python -m unittest -v tests/integration/test_platform_integration.py
uv run --with PyYAML python -m unittest -v tests/deployment/test_deployment_readiness.py
uv run python -m unittest -v tests/test_application_smoke.py
```

Die Workflows der Komponente enthalten weitere Prüfungen.

- Pre-commit — YAML, JSON, Ruff, Mypy, djLint.
- CodeQL, Bandit, OSSAR, OSV Scanner, SonarQube, Abdeckungsbericht an Codacy.
- Image-Builds mit SBOM und Herkunftsnachweisen.
- Kubernetes-Rendering und serverseitiger Testlauf, Swarm-Rendering und Funktionstests, Brückentest in kind.

## Betrieb und Anleitungen

- [Betrieb](docs/runbooks/operations.md)
- [Sicherung und Wiederherstellung](docs/runbooks/backup-restore.md)
- [Absicherung](docs/runbooks/security-hardening.md)
- [Sicherheit, Resilienz und Compliance](docs/runbooks/security-resilience-compliance.md)
- [WildFi-Erfassung](docs/runbooks/wildfi-ingestion.md)
- [Daten-Governance-Rechtsakt](docs/runbooks/data-governance-act.md)
- [Datenverordnung](docs/runbooks/data-act.md)
- [Datenkatalog und Datenmanagementplan](docs/runbooks/data-management-plan.md)
- [Export nach Zenodo](docs/runbooks/zenodo-export.md)
- [Export nach OpenAIRE](docs/runbooks/openaire-export.md)

Das [versionierte Wiki](docs/wiki/) dokumentiert Produktionsarchitektur, Bereitstellung, Konfiguration, Betriebsabläufe, Skalierung und Sicherheitsprüfungen.

## WildFi-Unterstützung

- MQTT — `$share/ingestors/wildfi/#`
- GPS / GNSS → `raw.gps`
- IMU, Umwelt, Nähe, Bewegung, Metadaten → `raw.sensor`
- `wildfi-decoder` — Offline-Binärdekodierung mit Rust-Starter und festgelegter Java-Dekoderversion.

[WildFi](docs/runbooks/wildfi-ingestion.md) · [`wildfi-decoder-config.yaml`](deploy/kubernetes/overlays/production/wildfi-decoder-config.yaml) · [`wildfi-decoder-job.yaml`](deploy/kubernetes/overlays/production/wildfi-decoder-job.yaml)

## Mitwirken

Lesen Sie vor einem Pull Request die Hinweise in [CONTRIBUTING.md](CONTRIBUTING.md).

[Einstieg für Mitwirkende](docs/community/contributor-onboarding.md) · [Leitfaden für die Entwicklergemeinschaft](docs/community/developer-community-playbook.md) · [Organisation der Gemeinschaft](docs/community/community-governance.md)

1. Ergänzen Sie Tests und führen Sie die obigen Prüfungen aus.
2. Erzeugen Sie bei Änderungen am Deployment Kubernetes- und Swarm-Manifeste ohne Platzhalter für die Produktion.
3. Aktualisieren Sie bei sichtbaren Änderungen README, Wiki, Anleitungen und Community-Dokumentation. Erstellen Sie einen klar umrissenen Commit und übertragen Sie ihn auf GitHub.

[Verhaltenskodex](CODE_OF_CONDUCT.md) · [Sicherheitsprobleme vertraulich melden](SECURITY.md)

## Lizenz

[LICENSE](LICENSE)
