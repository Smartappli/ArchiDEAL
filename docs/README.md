# ArchiDEAL · Documentation

[![Component CI](https://github.com/Smartappli/ArchiDEAL/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/ArchiDEAL/actions/workflows/components.yml) [![Architecture Smoke](https://github.com/Smartappli/ArchiDEAL/actions/workflows/architecture-smoke.yml/badge.svg?branch=main)](https://github.com/Smartappli/ArchiDEAL/actions/workflows/architecture-smoke.yml) [![Security](https://github.com/Smartappli/ArchiDEAL/actions/workflows/security.yml/badge.svg?branch=main)](https://github.com/Smartappli/ArchiDEAL/actions/workflows/security.yml) [![Production manifests](https://github.com/Smartappli/ArchiDEAL/actions/workflows/production-manifests.yml/badge.svg?branch=main)](https://github.com/Smartappli/ArchiDEAL/actions/workflows/production-manifests.yml) [![Release images](https://github.com/Smartappli/ArchiDEAL/actions/workflows/release-images.yml/badge.svg?branch=main)](https://github.com/Smartappli/ArchiDEAL/actions/workflows/release-images.yml)

[![PostgreSQL 19.0](https://img.shields.io/badge/PostgreSQL-19.0-336791)](../compose.yaml) [![Kafka 4.4.0](https://img.shields.io/badge/Kafka-4.4.0-252F3E)](../compose.yaml) [![APISIX 3.21.0](https://img.shields.io/badge/APISIX-3.21.0-D53742)](../deploy/apisix-runtime/Dockerfile) [![Flink 2.2.2](https://img.shields.io/badge/Flink-2.2.2-B72860)](../components/DEALIoT/docker-compose.yml) [![RustFS 1.0.7](https://img.shields.io/badge/RustFS-1.0.7-007863)](../components/DEALIoT/docker-compose.yml) [![License AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-555E78)](../LICENSE)

| Guide | 01 | 02 | 03 |
| --- | --- | --- | --- |
| [Français](fr/README.md) | [Première visite](fr/10-start.md) | [Atelier terrain](fr/20-field.md) | [TP avec corrigé](fr/30-replay.md) |
| [English](en/README.md) | [First visit](en/10-start.md) | [Field workshop](en/20-field.md) | [Worked lab](en/30-replay.md) |
| [Deutsch](de/README.md) | [Einstieg](de/10-start.md) | [Feldworkshop](de/20-field.md) | [Übung mit Lösung](de/30-replay.md) |
| [Nederlands](nl/README.md) | [Eerste bezoek](nl/10-start.md) | [Veldworkshop](nl/20-field.md) | [Uitgewerkt practicum](nl/30-replay.md) |
| [Español](es/README.md) | [Primera visita](es/10-start.md) | [Taller de campo](es/20-field.md) | [Práctica resuelta](es/30-replay.md) |
| [Português](pt/README.md) | [Primeira visita](pt/10-start.md) | [Workshop de campo](pt/20-field.md) | [Exercício resolvido](pt/30-replay.md) |

## Laboratoire · Lab · Labor · Lab · Laboratorio · Laboratório

[Français](index.html#fr/30-replay) · [English](index.html#en/30-replay) · [Deutsch](index.html#de/30-replay) · [Nederlands](index.html#nl/30-replay) · [Español](index.html#es/30-replay) · [Português](index.html#pt/30-replay)

- **FR** · Ouvrez `docs/index.html` dans le navigateur depuis une copie locale. Exportez votre carnet avant de recharger la page.
- **EN** · Open `docs/index.html` in a browser from your local copy. Export the notebook before reloading.
- **DE** · Öffnen Sie `docs/index.html` aus Ihrer lokalen Kopie im Browser. Exportieren Sie das Protokoll vor dem Neuladen.
- **NL** · Open `docs/index.html` vanuit uw lokale kopie in de browser. Exporteer het verslag vóór het herladen.
- **ES** · Abre `docs/index.html` en el navegador desde una copia local. Exporta el cuaderno antes de volver a cargar la página.
- **PT** · Abra `docs/index.html` no navegador a partir da cópia local. Exporte o caderno antes de recarregar a página.

## Engineering references · English

The six handbooks explain the same architecture and exercises. These additional engineering references record implementation details, release gates and evidence requirements.

| Question | Reference |
| --- | --- |
| Who owns a path, topic or data store? | [Architecture](architecture.md) · [Source revisions](../sources.lock.json) |
| What does the target require? | [Deployment](deployment.md) · [Kubernetes](../deploy/kubernetes/README.md) · [Release decisions](production-readiness.md) |
| How do we verify a release? | [Supply chain](supply-chain.md) · [Verification policy](../deploy/kubernetes/supply-chain-policy.yaml) |
| Which indicators are measured? | [Objectives](slo.md) · [Alert runbook](runbooks/observability-alerts.md) |
| How do operators rehearse recovery? | [Backup and restore](runbooks/backup-restore.md) · [Disaster recovery](runbooks/disaster-recovery.md) |

## Maintaining this guide

The [Component CI workflow](https://github.com/Smartappli/ArchiDEAL/actions/workflows/components.yml?query=branch%3Amain) builds the `ArchiDEAL-handbook` ZIP. Extract the entire archive and open `index.html`. The exercises and diagrams work locally. Links to the source repository and GitHub Actions require a connection.

To reproduce the offline edition, use Node.js 24 and a local Chrome or Chromium executable. From the repository root, set `BROWSER_PATH` to that executable. A Linux example follows.

```bash
python scripts/check-docs.py
npm ci --prefix scripts/docs-tools --ignore-scripts
export BROWSER_PATH="$(command -v google-chrome)"
node scripts/build-handbook.cjs
node scripts/docs-tools/verify.cjs
```

Open `build/ArchiDEAL/index.html`. The renderer compiles the diagrams locally, without sending their content to an external service. Keep the whole output directory together when distributing it.

Review changes to Kafka envelopes, prefixes, upstream names, authorisation or health paths with the producer, consumer, gateway and interface owners. Adjust the smoke tests in the same pull request. Protect the main branch and promote the same signed image digests across environments.

Update all six editions together when a route, configuration, command, example or outcome changes. Keep filenames, code blocks and diagram structure aligned. Translate the surrounding text and the visible labels. Run `python scripts/check-docs.py` from the repository root.

[ArchiDEAL](../README.md)
