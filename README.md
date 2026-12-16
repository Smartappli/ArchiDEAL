# IoARR · Internet of Animal Raising Research

[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-IoARR-006451)](https://smartappli.github.io/IoARR/) [![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![Architecture Smoke](https://github.com/Smartappli/IoARR/actions/workflows/architecture-smoke.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/architecture-smoke.yml) [![Security](https://github.com/Smartappli/IoARR/actions/workflows/security.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/security.yml) [![Production manifests](https://github.com/Smartappli/IoARR/actions/workflows/production-manifests.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/production-manifests.yml) [![Release images](https://github.com/Smartappli/IoARR/actions/workflows/release-images.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/release-images.yml)

[![PostgreSQL 19.0](https://img.shields.io/badge/PostgreSQL-19.0-336791)](compose.yaml) [![Kafka 4.4.0](https://img.shields.io/badge/Kafka-4.4.0-252F3E)](compose.yaml) [![APISIX 3.21.0](https://img.shields.io/badge/APISIX-3.21.0-D53742)](deploy/apisix-runtime/Dockerfile) [![Flink 2.2.2](https://img.shields.io/badge/Flink-2.2.2-B72860)](components/IoARRIoT/docker-compose.yml) [![RustFS 1.0.7](https://img.shields.io/badge/RustFS-1.0.7-007863)](components/IoARRIoT/docker-compose.yml) [![License AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-555E78)](LICENSE)

Une station de suivi d’un troupeau transmet sa position GPS et une température de **21,5 °C**. Sa connexion coupe et elle renvoie la position. **Combien de mesures doit-on retrouver dans PostgreSQL ?** [Essayez le premier TP](https://smartappli.github.io/IoARR/lab.html#fr/30-replay) ou [publiez les deux messages sur une pile locale](docs/fr/12-events.md).

IoARR réunit dans une même plateforme de recherche en élevage l’acquisition MQTT, le stockage des mesures, le catalogue des modules et l’interface des opérateurs. Les guides proposent sept tutoriels, trois ateliers d’une heure et six travaux pratiques corrigés dans chaque langue.

**[IoARR · Documentation et travaux pratiques](https://smartappli.github.io/IoARR/)**

| Guide en ligne · Handbook | Laboratoire · Lab | Tutoriel · Tutorial | Atelier · Workshop | Markdown |
| --- | --- | --- | --- | --- |
| [Français](https://smartappli.github.io/IoARR/fr/) | [TP interactifs](https://smartappli.github.io/IoARR/lab.html#fr/30-replay) | [Première visite](docs/fr/10-start.md) | [Atelier terrain](docs/fr/20-field.md) | [FR](docs/fr/README.md) |
| [English](https://smartappli.github.io/IoARR/en/) | [Interactive labs](https://smartappli.github.io/IoARR/lab.html#en/30-replay) | [First visit](docs/en/10-start.md) | [Field workshop](docs/en/20-field.md) | [EN](docs/en/README.md) |
| [Deutsch](https://smartappli.github.io/IoARR/de/) | [Interaktive Übungen](https://smartappli.github.io/IoARR/lab.html#de/30-replay) | [Einstieg](docs/de/10-start.md) | [Feldworkshop](docs/de/20-field.md) | [DE](docs/de/README.md) |
| [Nederlands](https://smartappli.github.io/IoARR/nl/) | [Interactieve practica](https://smartappli.github.io/IoARR/lab.html#nl/30-replay) | [Eerste bezoek](docs/nl/10-start.md) | [Veldworkshop](docs/nl/20-field.md) | [NL](docs/nl/README.md) |
| [Español](https://smartappli.github.io/IoARR/es/) | [Prácticas interactivas](https://smartappli.github.io/IoARR/lab.html#es/30-replay) | [Primera visita](docs/es/10-start.md) | [Taller de campo](docs/es/20-field.md) | [ES](docs/es/README.md) |
| [Português](https://smartappli.github.io/IoARR/pt/) | [Exercícios interativos](https://smartappli.github.io/IoARR/lab.html#pt/30-replay) | [Primeira visita](docs/pt/10-start.md) | [Workshop de campo](docs/pt/20-field.md) | [PT](docs/pt/README.md) |

## Commencer sans installation

Ouvrez le [manuel en ligne](https://smartappli.github.io/IoARR/fr/) ou le [laboratoire interactif](https://smartappli.github.io/IoARR/lab.html#fr/30-replay). Les six TP comprennent 18 cas avec correction immédiate. Vous pouvez changer de langue en cours de route. Téléchargez votre carnet Markdown avant de recharger la page ou de fermer l’onglet.

### Utilisation hors ligne

**[Télécharger le manuel HTML dans GitHub Actions](https://github.com/Smartappli/IoARR/actions/workflows/components.yml?query=branch%3Amain)** · Ouvrez la dernière exécution réussie de « Component CI », puis téléchargez l’archive `IoARR-handbook` dans les artefacts. Décompressez-la et ouvrez `index.html`. Le manuel contient les six langues, les schémas et le laboratoire. GitHub peut demander une connexion pour le téléchargement.

Dans une copie locale du dépôt, ouvrez [`docs/index.html`](docs/index.html) dans un navigateur pour accéder directement au laboratoire. Sur GitHub, les [fiches des exercices](docs/README.md) restent lisibles sans JavaScript.

## Choisir son environnement

```mermaid
flowchart LR
  D["Station B17"] --> M[VerneMQ] --> B[IoARRIoT]
  B --> K[Kafka] --> C[IoARRData] --> P[(PostgreSQL 19)]
  O["Opérateur"] --> G[APISIX]
  G --> U[IoARRInterface]
  G --> H[IoARRHost]
  G --> R["Registre IoARRIoT"]
  G --> C
```

| Besoin | Environnement et résultat |
| --- | --- |
| [Suivre une mesure](docs/fr/10-start.md) | **A · Pile compacte** dans [compose.yaml](compose.yaml). Accéder aux quatre composants via APISIX et vérifier la persistance GPS et Sensor. |
| [Traiter un flux](docs/fr/14-stream.md) | **B · IoARRIoT** dans [components/IoARRIoT](components/IoARRIoT/README.md). Suivre les événements Kafka, lire les rejets et vérifier les points de contrôle de Flink dans [RustFS](docs/fr/13-rustfs.md). |
| [Étudier la cible de production](docs/fr/15-render.md) | **C · Kubernetes** dans [deploy/kubernetes](deploy/kubernetes/README.md). Générer les manifestes, inspecter les frontières réseau et préparer les preuves de reprise. |

## Première exécution locale

Depuis la racine du dépôt, avec Bash, Docker Compose v2 ou ultérieur, Python 3.12 ou ultérieur, PyYAML, Make et OpenSSL. Consultez le [pas à pas](docs/fr/10-start.md) pour préparer l’environnement Python. Le script de démarrage conserve tout fichier `.env` existant.

```bash
test -f .env || make bootstrap
make config
make validate
make up
make ps
make smoke
```

Ouvrez [l’interface locale](http://127.0.0.1:8080/). Le port est défini par `IOARR_HTTP_PORT` dans `.env`. Le test vérifie les révisions d’un appareil, le rejet des écritures périmées, la lecture autorisée des mesures et le rejeu GPS. La dernière ligne doit contenir `IoARR end-to-end smoke test passed`.

```bash
make logs
# Ctrl+C
make down
```

Les volumes persistent après l’arrêt. La pile compacte est destinée au développement. La cible Kubernetes est privée, réservée aux opérateurs d’une organisation et conditionnée aux [critères de mise en service](docs/production-readiness.md). L’image TimescaleDB de la pile B utilise un instantané de développement pour PostgreSQL 19.

## Aller plus loin

- [Manuel, tutoriels, ateliers et procédures techniques](docs/README.md)
- [Contrats et responsabilités](docs/architecture.md) · [Origine des composants](sources.lock.json) · [Validation des versions](docs/supply-chain.md)
- [Supervision](docs/fr/04-operations.md) · [Reprise](docs/fr/41-recovery.md) · [Dépannage](docs/fr/42-troubleshooting.md)
- [Mise à jour d’un VPS de développement](deploy/vps/README.md)

Le dépôt et les quatre composants sont sous [AGPL-3.0](LICENSE). Les dépendances tierces conservent leurs licences respectives.
