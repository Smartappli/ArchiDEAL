# IoARR · User and training guide

**Internet of Animal Raising Research**

[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-IoARR-006451)](https://smartappli.github.io/IoARR/en/) [![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![Architecture Smoke](https://github.com/Smartappli/IoARR/actions/workflows/architecture-smoke.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/architecture-smoke.yml) [![Security](https://github.com/Smartappli/IoARR/actions/workflows/security.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/security.yml) [![Production manifests](https://github.com/Smartappli/IoARR/actions/workflows/production-manifests.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/production-manifests.yml) [![Release images](https://github.com/Smartappli/IoARR/actions/workflows/release-images.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/release-images.yml)

[![PostgreSQL 19.0](https://img.shields.io/badge/PostgreSQL-19.0-336791)](../../compose.yaml) [![Kafka 4.4.0](https://img.shields.io/badge/Kafka-4.4.0-252F3E)](../../compose.yaml) [![APISIX 3.21.0](https://img.shields.io/badge/APISIX-3.21.0-D53742)](../../deploy/apisix-runtime/Dockerfile) [![Flink 2.2.2](https://img.shields.io/badge/Flink-2.2.2-B72860)](../../components/IoARRIoT/docker-compose.yml) [![RustFS 1.0.7](https://img.shields.io/badge/RustFS-1.0.7-007863)](../../components/IoARRIoT/docker-compose.yml) [![License AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-555E78)](../../LICENSE)

[Français](../fr/README.md) · **English** · [Deutsch](../de/README.md) · [Nederlands](../nl/README.md) · [Español](../es/README.md) · [Português](../pt/README.md)

[Interactive lab](../index.html#en/30-replay)

At 9 am, station B17 sends its GPS position and a temperature of 21.5 °C. The connection drops and B17 sends the position again. Would you expect two readings in the database, or three? [Try it in your browser](../index.html#en/30-replay). You can then follow the same readings from MQTT to PostgreSQL on your own machine.

[GitHub Actions](https://github.com/Smartappli/IoARR/actions/workflows/components.yml?query=branch%3Amain) · For offline reading, select a successful run, download `IoARR-handbook`, extract the ZIP and open `index.html`.

## What would you like to do?

- **Explore IoARR for the first time.** [Follow a reading](01-architecture.md), [start the four components](10-start.md) and [register a station](11-registry.md). Allow extra time for the first image build.
- **Check the data.** [Send two readings](12-events.md), replay one and [investigate a rejected camera message](21-streaming.md).
- **Practise handling an incident.** [Inspect the Kubernetes resources locally](15-render.md), [review the alerts](43-alerts.md) and [decide when to resume writes](22-recovery.md). All exercises use synthetic data.

The language links at the top of each page open the same lesson. Run Bash blocks from the repository root unless told otherwise. Durations are estimates and exclude downloads.

## Handbook

- [Where does a temperature reading go?](01-architecture.md)
- [Identity, validation and storage](02-contracts.md)
- [Access, routes and isolation](03-access.md)
- [Monitor from browser to PostgreSQL](04-operations.md)
- [Prepare a release decision](05-production.md)
- [Use the operator console](06-interface.md)

## Guided tutorials

- [First local session](10-start.md)
- [Register a device without losing an edit](11-registry.md)
- [Publish a location and a temperature](12-events.md)
- [Retrieve an earlier object version](13-rustfs.md)
- [Trace a Flink job to storage](14-stream.md)
- [Inspect Kubernetes without deploying](15-render.md)
- [Integrate a GPS source over HTTP](16-http.md)

## Team workshops

- [Workshop · Accept a field station](20-field.md)
- [Workshop · Investigate a silent camera](21-streaming.md)
- [Workshop · Decide when to resume service](22-recovery.md)

## Lab exercises with solutions

- [Lab 1 · How many readings?](30-replay.md)
- [Lab 2 · Diagnose an edit conflict](31-revisions.md)
- [Lab 3 · Restore a version](32-storage.md)
- [Lab 4 · Calculate an error budget](33-budget.md)
- [Lab 5 · Measure freshness](34-lag.md)
- [Lab 6 · Select a recovery point](35-release.md)

## Reference

- [Settings, versions and commands](40-config.md)
- [Backup and recovery](41-recovery.md)
- [Troubleshoot by symptom](42-troubleshooting.md)
- [Respond to the 25 Kubernetes alerts](43-alerts.md)

## Technical sources

[IoARRIoT](../../components/IoARRIoT/README.md) · [IoARRHost](../../components/IoARRHost/README.md) · [IoARRData](../../components/IoARRData/README.md) · [IoARRInterface](../../components/IoARRInterface/README.md) · [Kubernetes](../../deploy/kubernetes/README.md)
