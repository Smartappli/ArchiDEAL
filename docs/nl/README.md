# IoARR · Gebruikers- en opleidingsgids

**Internet of Animal Raising Research**

[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-IoARR-006451)](https://smartappli.github.io/IoARR/nl/) [![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![Architecture Smoke](https://github.com/Smartappli/IoARR/actions/workflows/architecture-smoke.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/architecture-smoke.yml) [![Security](https://github.com/Smartappli/IoARR/actions/workflows/security.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/security.yml) [![Production manifests](https://github.com/Smartappli/IoARR/actions/workflows/production-manifests.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/production-manifests.yml) [![Release images](https://github.com/Smartappli/IoARR/actions/workflows/release-images.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/release-images.yml)

[![PostgreSQL 19.0](https://img.shields.io/badge/PostgreSQL-19.0-336791)](../../compose.yaml) [![Kafka 4.4.0](https://img.shields.io/badge/Kafka-4.4.0-252F3E)](../../compose.yaml) [![APISIX 3.21.0](https://img.shields.io/badge/APISIX-3.21.0-D53742)](../../deploy/apisix-runtime/Dockerfile) [![Flink 2.2.2](https://img.shields.io/badge/Flink-2.2.2-B72860)](../../components/IoARRIoT/docker-compose.yml) [![RustFS 1.0.7](https://img.shields.io/badge/RustFS-1.0.7-007863)](../../components/IoARRIoT/docker-compose.yml) [![License AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-555E78)](../../LICENSE)

[Français](../fr/README.md) · [English](../en/README.md) · [Deutsch](../de/README.md) · **Nederlands** · [Español](../es/README.md) · [Português](../pt/README.md)

[Interactief lab](../index.html#nl/30-replay)

Om 9 uur stuurt station B17 een gps-positie en een temperatuur van 21,5 °C door. De verbinding valt weg en B17 stuurt de positie opnieuw. Hoeveel metingen vindt u straks in de databank, twee of drie? [Probeer het in uw browser](../index.html#nl/30-replay). Daarna kunt u op uw eigen computer volgen hoe de metingen via MQTT in PostgreSQL terechtkomen.

[GitHub Actions](https://github.com/Smartappli/IoARR/actions/workflows/components.yml?query=branch%3Amain) · Kies voor offline lezen een geslaagde uitvoering, download `IoARR-handbook`, pak het ZIP-bestand uit en open `index.html`.

## Waar wilt u beginnen?

- **Kennismaken met IoARR.** [Volg een meting](01-architecture.md), [start de vier componenten](10-start.md) en [registreer een station](11-registry.md). Reken de eerste keer wat extra tijd om de images te bouwen.
- **Gegevens controleren.** [Verstuur twee metingen](12-events.md), stuur er een opnieuw en [onderzoek waarom een camerabericht is geweigerd](21-streaming.md).
- **Een incident oefenen.** [Bekijk de Kubernetes-resources lokaal](15-render.md), [neem de meldingen door](43-alerts.md) en [beslis wanneer schrijven weer mag](22-recovery.md). Alle oefeningen gebruiken fictieve gegevens.

De taallinks bovenaan openen dezelfde les. Voer Bash-blokken uit in de hoofdmap van de repository, tenzij anders vermeld. Tijden zijn schattingen zonder downloads.

## Handboek

- [Welke weg legt een temperatuurmeting af?](01-architecture.md)
- [Identiteit, validatie en opslag](02-contracts.md)
- [Toegang, routes en isolatie](03-access.md)
- [Bewaking van browser tot PostgreSQL](04-operations.md)
- [Een productiebesluit voorbereiden](05-production.md)
- [De beheerconsole gebruiken](06-interface.md)

## Stapsgewijze handleidingen

- [Eerste lokale sessie](10-start.md)
- [Een apparaat registreren zonder wijzigingen te verliezen](11-registry.md)
- [Een positie en een temperatuur publiceren](12-events.md)
- [Een eerdere objectversie terughalen](13-rustfs.md)
- [Volg een Flink-taak tot de opslag](14-stream.md)
- [Kubernetes onderzoeken zonder uitrol](15-render.md)
- [Een gps-bron koppelen via HTTP](16-http.md)

## Groepsworkshops

- [Workshop · Een veldstation opleveren](20-field.md)
- [Workshop · Onderzoek een stille camera](21-streaming.md)
- [Workshop · Beslissen over dienstherstel](22-recovery.md)

## Practica met oplossingen

- [Practicum 1 · Hoeveel metingen?](30-replay.md)
- [Practicum 2 · Een conflict herkennen](31-revisions.md)
- [Practicum 3 · Een versie herstellen](32-storage.md)
- [Practicum 4 · Een foutbudget berekenen](33-budget.md)
- [Practicum 5 · Actualiteit meten](34-lag.md)
- [Practicum 6 · Een herstelpunt kiezen](35-release.md)

## Naslagwerk

- [Instellingen, versies en opdrachten](40-config.md)
- [Back-up en herstel](41-recovery.md)
- [Problemen per symptoom oplossen](42-troubleshooting.md)
- [Reageren op de 25 Kubernetes-meldingen](43-alerts.md)

## Technische bronnen

[IoARRIoT](../../components/IoARRIoT/README.nl.md) · [IoARRHost](../../components/IoARRHost/README.nl.md) · [IoARRData](../../components/IoARRData/README.nl.md) · [IoARRInterface](../../components/IoARRInterface/README.nl.md) · [Kubernetes](../../deploy/kubernetes/README.md)
