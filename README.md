# IoARR · Internet of Animal Raising Research

**English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Nederlands](README.nl.md) · [Español](README.es.md) · [Português](README.pt.md)

[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-IoARR-006451)](https://smartappli.github.io/IoARR/) [![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![Architecture Smoke](https://github.com/Smartappli/IoARR/actions/workflows/architecture-smoke.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/architecture-smoke.yml) [![Security](https://github.com/Smartappli/IoARR/actions/workflows/security.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/security.yml) [![Production manifests](https://github.com/Smartappli/IoARR/actions/workflows/production-manifests.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/production-manifests.yml) [![Release images](https://github.com/Smartappli/IoARR/actions/workflows/release-images.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/release-images.yml)

[![PostgreSQL 19.0](https://img.shields.io/badge/PostgreSQL-19.0-336791)](compose.yaml) [![Kafka 4.4.0](https://img.shields.io/badge/Kafka-4.4.0-252F3E)](compose.yaml) [![APISIX 3.21.0](https://img.shields.io/badge/APISIX-3.21.0-D53742)](deploy/apisix-runtime/Dockerfile) [![Flink 2.2.2](https://img.shields.io/badge/Flink-2.2.2-B72860)](components/IoARRIoT/docker-compose.yml) [![RustFS 1.0.7](https://img.shields.io/badge/RustFS-1.0.7-007863)](components/IoARRIoT/docker-compose.yml) [![License AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-555E78)](LICENSE)

IoARR helps livestock researchers follow a reading from the field to the database. [IoARRIoT](components/IoARRIoT/README.md) receives MQTT messages and [IoARRData](components/IoARRData/README.md) stores the measurements. Open [IoARRInterface](components/IoARRInterface/README.md) to check a device or inspect the modules listed in [IoARRHost](components/IoARRHost/README.md).

A tracking station sends its position and a temperature of **21.5 °C**. After reconnecting, it sends the same position again. **How many readings should PostgreSQL store?** [Try the first lab](https://smartappli.github.io/IoARR/lab.html#en/30-replay) or [publish the messages locally](docs/en/12-events.md).

## Start in your browser

The [online handbook](https://smartappli.github.io/IoARR/en/) includes seven tutorials, three one-hour workshops and six [interactive labs](https://smartappli.github.io/IoARR/lab.html#en/30-replay). Work through 18 cases with immediate feedback. You can switch languages without losing your answers. Download your Markdown notebook before reloading or closing the tab.

| Online handbook | Interactive labs | Tutorial | Workshop | Markdown |
| --- | --- | --- | --- | --- |
| [English](https://smartappli.github.io/IoARR/en/) | [Interactive labs](https://smartappli.github.io/IoARR/lab.html#en/30-replay) | [First visit](docs/en/10-start.md) | [Field workshop](docs/en/20-field.md) | [EN](docs/en/README.md) |
| [Français](https://smartappli.github.io/IoARR/fr/) | [TP interactifs](https://smartappli.github.io/IoARR/lab.html#fr/30-replay) | [Première visite](docs/fr/10-start.md) | [Atelier terrain](docs/fr/20-field.md) | [FR](docs/fr/README.md) |
| [Deutsch](https://smartappli.github.io/IoARR/de/) | [Interaktive Übungen](https://smartappli.github.io/IoARR/lab.html#de/30-replay) | [Einstieg](docs/de/10-start.md) | [Feldworkshop](docs/de/20-field.md) | [DE](docs/de/README.md) |
| [Nederlands](https://smartappli.github.io/IoARR/nl/) | [Interactieve practica](https://smartappli.github.io/IoARR/lab.html#nl/30-replay) | [Eerste bezoek](docs/nl/10-start.md) | [Veldworkshop](docs/nl/20-field.md) | [NL](docs/nl/README.md) |
| [Español](https://smartappli.github.io/IoARR/es/) | [Prácticas interactivas](https://smartappli.github.io/IoARR/lab.html#es/30-replay) | [Primera visita](docs/es/10-start.md) | [Taller de campo](docs/es/20-field.md) | [ES](docs/es/README.md) |
| [Português](https://smartappli.github.io/IoARR/pt/) | [Exercícios interativos](https://smartappli.github.io/IoARR/lab.html#pt/30-replay) | [Primeira visita](docs/pt/10-start.md) | [Workshop de campo](docs/pt/20-field.md) | [PT](docs/pt/README.md) |

### Work offline

Open the latest successful [Component CI run](https://github.com/Smartappli/IoARR/actions/workflows/components.yml?query=branch%3Amain) and download the `IoARR-handbook` artifact. Extract the entire archive and open `index.html`. It includes all six languages, the diagrams and the labs. GitHub may ask you to sign in to download the archive.

If you already have a local copy of the repository, open [`docs/index.html`](docs/index.html#en/30-replay) in a browser. The [written exercises](docs/en/README.md) also work without JavaScript.

## Choose an environment

```mermaid
flowchart LR
  D["Station B17"] --> M[VerneMQ] --> B[IoARRIoT]
  B --> K[Kafka] --> C[IoARRData] --> P[(PostgreSQL 19)]
  O["Operator"] --> G[APISIX]
  G --> U[IoARRInterface]
  G --> H[IoARRHost]
  G --> R["IoARRIoT registry"]
  G --> C
```

| Goal | Environment and expected result |
| --- | --- |
| [Follow one reading](docs/en/10-start.md) | **A · Compact stack** in [compose.yaml](compose.yaml). Access all four components through APISIX and verify that the GPS and Sensor services store the readings. |
| [Process a stream](docs/en/14-stream.md) | **B · IoARRIoT** in [components/IoARRIoT](components/IoARRIoT/README.md). Trace Kafka events, inspect rejected messages and check Flink checkpoints in [RustFS](docs/en/13-rustfs.md). |
| [Review the production setup](docs/en/15-render.md) | **C · Kubernetes** in [deploy/kubernetes](deploy/kubernetes/README.md). Render the manifests, inspect network boundaries and collect evidence from recovery tests. |

## Run the compact stack locally

Run these commands from the repository root with Bash, Docker Compose v2 or later, Python 3.12 or later, PyYAML, Make and OpenSSL. Follow the [setup guide](docs/en/10-start.md) to prepare Python. The bootstrap script preserves any existing `.env` file.

```bash
test -f .env || make bootstrap
make config
make validate
make up
make ps
make smoke
```

Open the [local console](http://127.0.0.1:8080/). The `IOARR_HTTP_PORT` setting in `.env` controls the port. The smoke test checks device revisions, rejection of stale writes, authorized reads and replay of a GPS event. Look for `IoARR end-to-end smoke test passed` on the last line.

```bash
make logs
# Ctrl+C
make down
```

Stopping the stack preserves the volumes. Use the compact stack for development. The private Kubernetes environment is intended for operators in a single organization and is subject to the [production readiness criteria](docs/production-readiness.md). The TimescaleDB image in environment B uses a development snapshot for PostgreSQL 19.

## Further reading

- [Handbook, tutorials, workshops and runbooks](docs/README.md)
- [Contracts and responsibilities](docs/architecture.md) · [Component sources](sources.lock.json) · [Release verification](docs/supply-chain.md)
- [Monitoring](docs/en/04-operations.md) · [Recovery](docs/en/41-recovery.md) · [Troubleshooting](docs/en/42-troubleshooting.md)
- [Updating a development VPS](deploy/vps/README.md)

The repository and its four components are licensed under [AGPL-3.0](LICENSE). Third-party dependencies retain their own licenses.
