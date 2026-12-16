# IoARR · Documentation

[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-IoARR-006451)](https://smartappli.github.io/IoARR/) [![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![Architecture Smoke](https://github.com/Smartappli/IoARR/actions/workflows/architecture-smoke.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/architecture-smoke.yml) [![Security](https://github.com/Smartappli/IoARR/actions/workflows/security.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/security.yml) [![Production manifests](https://github.com/Smartappli/IoARR/actions/workflows/production-manifests.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/production-manifests.yml) [![Release images](https://github.com/Smartappli/IoARR/actions/workflows/release-images.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/release-images.yml)

[![PostgreSQL 19.0](https://img.shields.io/badge/PostgreSQL-19.0-336791)](../compose.yaml) [![Kafka 4.4.0](https://img.shields.io/badge/Kafka-4.4.0-252F3E)](../compose.yaml) [![APISIX 3.21.0](https://img.shields.io/badge/APISIX-3.21.0-D53742)](../deploy/apisix-runtime/Dockerfile) [![Flink 2.2.2](https://img.shields.io/badge/Flink-2.2.2-B72860)](../components/IoARRIoT/docker-compose.yml) [![RustFS 1.0.7](https://img.shields.io/badge/RustFS-1.0.7-007863)](../components/IoARRIoT/docker-compose.yml) [![License AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-555E78)](../LICENSE)

**[IoARR · Documentation et travaux pratiques](https://smartappli.github.io/IoARR/)**

| Guide en ligne · Handbook | Laboratoire · Lab | Tutoriel · Tutorial | Atelier · Workshop | Markdown |
| --- | --- | --- | --- | --- |
| [Français](https://smartappli.github.io/IoARR/fr/) | [TP interactifs](https://smartappli.github.io/IoARR/lab.html#fr/30-replay) | [Première visite](fr/10-start.md) | [Atelier terrain](fr/20-field.md) | [FR](fr/README.md) |
| [English](https://smartappli.github.io/IoARR/en/) | [Interactive labs](https://smartappli.github.io/IoARR/lab.html#en/30-replay) | [First visit](en/10-start.md) | [Field workshop](en/20-field.md) | [EN](en/README.md) |
| [Deutsch](https://smartappli.github.io/IoARR/de/) | [Interaktive Übungen](https://smartappli.github.io/IoARR/lab.html#de/30-replay) | [Einstieg](de/10-start.md) | [Feldworkshop](de/20-field.md) | [DE](de/README.md) |
| [Nederlands](https://smartappli.github.io/IoARR/nl/) | [Interactieve practica](https://smartappli.github.io/IoARR/lab.html#nl/30-replay) | [Eerste bezoek](nl/10-start.md) | [Veldworkshop](nl/20-field.md) | [NL](nl/README.md) |
| [Español](https://smartappli.github.io/IoARR/es/) | [Prácticas interactivas](https://smartappli.github.io/IoARR/lab.html#es/30-replay) | [Primera visita](es/10-start.md) | [Taller de campo](es/20-field.md) | [ES](es/README.md) |
| [Português](https://smartappli.github.io/IoARR/pt/) | [Exercícios interativos](https://smartappli.github.io/IoARR/lab.html#pt/30-replay) | [Primeira visita](pt/10-start.md) | [Workshop de campo](pt/20-field.md) | [PT](pt/README.md) |

## Hors ligne · Offline · Sin conexión · Sem ligação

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

The [Component CI workflow](https://github.com/Smartappli/IoARR/actions/workflows/components.yml?query=branch%3Amain) builds the `IoARR-handbook` ZIP. Extract the entire archive and open `index.html`. The exercises and diagrams work locally. Links to the source repository and GitHub Actions require a connection.

On each push to `main`, [Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) verifies the six handbooks and exercises, then publishes the same HTML files to [GitHub Pages](https://smartappli.github.io/IoARR/). A manual run on `main` can republish the site. Pull requests only build and test the handbook.

To reproduce the offline edition, use Node.js 24 and a local Chrome or Chromium executable. From the repository root, set `BROWSER_PATH` to that executable. A Linux example follows.

```bash
python scripts/check-docs.py
npm ci --prefix scripts/docs-tools --ignore-scripts
export BROWSER_PATH="$(command -v google-chrome)"
node scripts/build-handbook.cjs
node scripts/docs-tools/verify.cjs
```

Open `build/IoARR/index.html`. The renderer compiles the diagrams locally, without sending their content to an external service. Keep the whole output directory together when distributing it.

Review changes to Kafka envelopes, prefixes, upstream names, authorisation or health paths with the producer, consumer, gateway and interface owners. Adjust the smoke tests in the same pull request. Protect the main branch and promote the same signed image digests across environments.

Update all six editions together when a route, configuration, command, example or outcome changes. Keep filenames, code blocks and diagram structure aligned. Translate the surrounding text and the visible labels. Run `python scripts/check-docs.py` from the repository root.

[IoARR](../README.md)
