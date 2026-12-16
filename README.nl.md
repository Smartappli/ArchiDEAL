# IoARR · Internet of Animal Raising Research

[English](README.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Nederlands** · [Español](README.es.md) · [Português](README.pt.md)

[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-IoARR-006451)](https://smartappli.github.io/IoARR/) [![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![Architecture Smoke](https://github.com/Smartappli/IoARR/actions/workflows/architecture-smoke.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/architecture-smoke.yml) [![Security](https://github.com/Smartappli/IoARR/actions/workflows/security.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/security.yml) [![Production manifests](https://github.com/Smartappli/IoARR/actions/workflows/production-manifests.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/production-manifests.yml) [![Release images](https://github.com/Smartappli/IoARR/actions/workflows/release-images.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/release-images.yml)

[![PostgreSQL 19.0](https://img.shields.io/badge/PostgreSQL-19.0-336791)](compose.yaml) [![Kafka 4.4.0](https://img.shields.io/badge/Kafka-4.4.0-252F3E)](compose.yaml) [![APISIX 3.21.0](https://img.shields.io/badge/APISIX-3.21.0-D53742)](deploy/apisix-runtime/Dockerfile) [![Flink 2.2.2](https://img.shields.io/badge/Flink-2.2.2-B72860)](components/IoARRIoT/docker-compose.yml) [![RustFS 1.0.7](https://img.shields.io/badge/RustFS-1.0.7-007863)](components/IoARRIoT/docker-compose.yml) [![License AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-555E78)](LICENSE)

Met IoARR volgen onderzoekers in de veehouderij een meting van het veld tot in de databank. [IoARRIoT](components/IoARRIoT/README.nl.md) ontvangt de MQTT-berichten en [IoARRData](components/IoARRData/README.nl.md) slaat de metingen op. Open [IoARRInterface](components/IoARRInterface/README.nl.md) om een apparaatfiche te controleren of de modules uit de catalogus van [IoARRHost](components/IoARRHost/README.nl.md) te bekijken.

Een meetstation verstuurt zijn positie en een temperatuur van **21,5 °C**. Zodra de verbinding hersteld is, verstuurt het dezelfde positie opnieuw. **Hoeveel metingen moet PostgreSQL opslaan?** [Probeer het eerste practicum](https://smartappli.github.io/IoARR/lab.html#nl/30-replay) of [verstuur de berichten lokaal](docs/nl/12-events.md).

## Begin in de browser

De [onlinehandleiding](https://smartappli.github.io/IoARR/nl/) bevat zeven tutorials, drie workshops van een uur en zes [interactieve practica](https://smartappli.github.io/IoARR/lab.html#nl/30-replay). Bij alle 18 opgaven krijg je meteen feedback. Je kunt van taal wisselen zonder je antwoorden te verliezen. Download je verslag als Markdown-bestand voordat je de pagina vernieuwt of het tabblad sluit.

| Onlinehandleiding | Interactieve practica | Tutorial | Workshop | Markdown |
| --- | --- | --- | --- | --- |
| [English](https://smartappli.github.io/IoARR/en/) | [Interactive labs](https://smartappli.github.io/IoARR/lab.html#en/30-replay) | [First visit](docs/en/10-start.md) | [Field workshop](docs/en/20-field.md) | [EN](docs/en/README.md) |
| [Français](https://smartappli.github.io/IoARR/fr/) | [TP interactifs](https://smartappli.github.io/IoARR/lab.html#fr/30-replay) | [Première visite](docs/fr/10-start.md) | [Atelier terrain](docs/fr/20-field.md) | [FR](docs/fr/README.md) |
| [Deutsch](https://smartappli.github.io/IoARR/de/) | [Interaktive Übungen](https://smartappli.github.io/IoARR/lab.html#de/30-replay) | [Einstieg](docs/de/10-start.md) | [Feldworkshop](docs/de/20-field.md) | [DE](docs/de/README.md) |
| [Nederlands](https://smartappli.github.io/IoARR/nl/) | [Interactieve practica](https://smartappli.github.io/IoARR/lab.html#nl/30-replay) | [Eerste bezoek](docs/nl/10-start.md) | [Veldworkshop](docs/nl/20-field.md) | [NL](docs/nl/README.md) |
| [Español](https://smartappli.github.io/IoARR/es/) | [Prácticas interactivas](https://smartappli.github.io/IoARR/lab.html#es/30-replay) | [Primera visita](docs/es/10-start.md) | [Taller de campo](docs/es/20-field.md) | [ES](docs/es/README.md) |
| [Português](https://smartappli.github.io/IoARR/pt/) | [Exercícios interativos](https://smartappli.github.io/IoARR/lab.html#pt/30-replay) | [Primeira visita](docs/pt/10-start.md) | [Workshop de campo](docs/pt/20-field.md) | [PT](docs/pt/README.md) |

### Offline werken

Open de meest recente geslaagde uitvoering van [Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml?query=branch%3Amain) en download het bestand `IoARR-handbook` onder de artefacten. Pak het hele archief uit en open `index.html`. Het bevat alle zes taalversies, de schema’s en de practica. GitHub kan je vragen om je aan te melden voor de download.

Heb je al een lokale kopie van de repository, open dan [`docs/index.html`](docs/index.html#nl/30-replay) in de browser. De [opgaven](docs/nl/README.md) zijn ook zonder JavaScript te lezen.

## Kies een omgeving

```mermaid
flowchart LR
  D["Meetstation B17"] --> M[VerneMQ] --> B[IoARRIoT]
  B --> K[Kafka] --> C[IoARRData] --> P[(PostgreSQL 19)]
  O["Beheerder"] --> G[APISIX]
  G --> U[IoARRInterface]
  G --> H[IoARRHost]
  G --> R["IoARRIoT-register"]
  G --> C
```

| Doel | Omgeving en verwacht resultaat |
| --- | --- |
| [Een meting volgen](docs/nl/10-start.md) | **A · Compacte omgeving** in [compose.yaml](compose.yaml). Bereik de vier componenten via APISIX en controleer of de diensten GPS en Sensor de metingen opslaan. |
| [Een gegevensstroom verwerken](docs/nl/14-stream.md) | **B · IoARRIoT** in [components/IoARRIoT](components/IoARRIoT/README.nl.md). Volg Kafka-gebeurtenissen, bekijk geweigerde berichten en controleer de checkpoints van Flink in [RustFS](docs/nl/13-rustfs.md). |
| [De productieomgeving beoordelen](docs/nl/15-render.md) | **C · Kubernetes** in [deploy/kubernetes](deploy/kubernetes/README.md). Genereer de manifesten, controleer de netwerkgrenzen en leg de resultaten van de hersteltests vast. |

## Start de compacte omgeving lokaal

Voer deze opdrachten uit in de hoofdmap van de repository. Je hebt Bash, Docker Compose v2 of hoger, Python 3.12 of hoger, PyYAML, Make en OpenSSL nodig. Volg de [instructies](docs/nl/10-start.md) om Python in te stellen. Het opstartscript behoudt een bestaand `.env`-bestand.

```bash
test -f .env || make bootstrap
make config
make validate
make up
make ps
make smoke
```

Open de [lokale webconsole](http://127.0.0.1:8080/). De instelling `IOARR_HTTP_PORT` in `.env` bepaalt de poort. De test controleert apparaatrevisies, de weigering van verouderde schrijfacties, het toegestane uitlezen van metingen en de herhaalde levering van een GPS-bericht. De laatste regel moet `IoARR end-to-end smoke test passed` bevatten.

```bash
make logs
# Ctrl+C
make down
```

Na het stoppen blijven de volumes behouden. Gebruik de compacte omgeving voor ontwikkeling. De afgeschermde Kubernetes-omgeving is bedoeld voor de beheerders van één organisatie en moet voldoen aan de [voorwaarden voor ingebruikname](docs/production-readiness.md). De TimescaleDB-image in omgeving B gebruikt een ontwikkelversie voor PostgreSQL 19.

## Meer informatie

- [Handleiding, tutorials, workshops en beheerprocedures](docs/README.md)
- [Afspraken en verantwoordelijkheden](docs/architecture.md) · [Herkomst van de componenten](sources.lock.json) · [Releasecontrole](docs/supply-chain.md)
- [Monitoring](docs/nl/04-operations.md) · [Herstel](docs/nl/41-recovery.md) · [Problemen oplossen](docs/nl/42-troubleshooting.md)
- [Een ontwikkel-VPS bijwerken](deploy/vps/README.md)

De repository en de vier componenten vallen onder de [AGPL-3.0](LICENSE). Afhankelijkheden van derden behouden hun eigen licenties.
