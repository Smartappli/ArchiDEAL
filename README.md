# ArchiDEAL · Du capteur à la donnée

[![Component CI](https://github.com/Smartappli/ArchiDEAL/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/ArchiDEAL/actions/workflows/components.yml) [![Architecture Smoke](https://github.com/Smartappli/ArchiDEAL/actions/workflows/architecture-smoke.yml/badge.svg?branch=main)](https://github.com/Smartappli/ArchiDEAL/actions/workflows/architecture-smoke.yml) [![Security](https://github.com/Smartappli/ArchiDEAL/actions/workflows/security.yml/badge.svg?branch=main)](https://github.com/Smartappli/ArchiDEAL/actions/workflows/security.yml) [![Production manifests](https://github.com/Smartappli/ArchiDEAL/actions/workflows/production-manifests.yml/badge.svg?branch=main)](https://github.com/Smartappli/ArchiDEAL/actions/workflows/production-manifests.yml) [![Release images](https://github.com/Smartappli/ArchiDEAL/actions/workflows/release-images.yml/badge.svg?branch=main)](https://github.com/Smartappli/ArchiDEAL/actions/workflows/release-images.yml)

[![PostgreSQL 19.0](https://img.shields.io/badge/PostgreSQL-19.0-336791)](compose.yaml) [![Kafka 4.4.0](https://img.shields.io/badge/Kafka-4.4.0-252F3E)](compose.yaml) [![APISIX 3.21.0](https://img.shields.io/badge/APISIX-3.21.0-D53742)](deploy/apisix-runtime/Dockerfile) [![Flink 2.2.2](https://img.shields.io/badge/Flink-2.2.2-B72860)](components/DEALIoT/docker-compose.yml) [![RustFS 1.0.7](https://img.shields.io/badge/RustFS-1.0.7-007863)](components/DEALIoT/docker-compose.yml) [![License AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-555E78)](LICENSE)

Une station transmet sa position GPS et une température de **21,5 °C**. Sa connexion coupe et elle renvoie la position. **Combien de mesures doit-on retrouver dans PostgreSQL ?** [Essayez le premier TP](docs/fr/30-replay.md) ou [publiez les deux messages sur une pile locale](docs/fr/12-events.md).

ArchiDEAL réunit l’acquisition MQTT, le stockage des mesures, le catalogue des modules et l’interface des opérateurs. Les guides proposent sept tutoriels, trois ateliers d’une heure et six travaux pratiques corrigés dans chaque langue.

| Guide · Handbook | 01 | 02 | 03 |
| --- | --- | --- | --- |
| [Français](docs/fr/README.md) | [Première visite](docs/fr/10-start.md) | [Atelier terrain](docs/fr/20-field.md) | [TP avec corrigé](docs/fr/30-replay.md) |
| [English](docs/en/README.md) | [First visit](docs/en/10-start.md) | [Field workshop](docs/en/20-field.md) | [Worked lab](docs/en/30-replay.md) |
| [Deutsch](docs/de/README.md) | [Einstieg](docs/de/10-start.md) | [Feldworkshop](docs/de/20-field.md) | [Übung mit Lösung](docs/de/30-replay.md) |
| [Nederlands](docs/nl/README.md) | [Eerste bezoek](docs/nl/10-start.md) | [Veldworkshop](docs/nl/20-field.md) | [Uitgewerkt practicum](docs/nl/30-replay.md) |
| [Español](docs/es/README.md) | [Primera visita](docs/es/10-start.md) | [Taller de campo](docs/es/20-field.md) | [Práctica resuelta](docs/es/30-replay.md) |
| [Português](docs/pt/README.md) | [Primeira visita](docs/pt/10-start.md) | [Workshop de campo](docs/pt/20-field.md) | [Exercício resolvido](docs/pt/30-replay.md) |

## Commencer sans installation

**[Télécharger le manuel HTML dans GitHub Actions](https://github.com/Smartappli/ArchiDEAL/actions/workflows/components.yml?query=branch%3Amain)** · Ouvrez la dernière exécution réussie de « Component CI », puis téléchargez l’archive `ArchiDEAL-handbook` dans les artefacts. Décompressez-la et ouvrez `index.html`. Le manuel contient les six langues, les schémas et le laboratoire. GitHub peut demander une connexion pour le téléchargement.

Ouvrez [`docs/index.html`](docs/index.html) dans un navigateur depuis une copie locale du dépôt. Le laboratoire fonctionne hors ligne. Résolvez les 18 cas, changez de langue sans perdre vos réponses et téléchargez votre carnet Markdown avant de fermer l’onglet. Sur GitHub, les [fiches des exercices](docs/README.md) restent lisibles sans JavaScript.

## Choisir son environnement

```mermaid
flowchart LR
  D["Station B17"] --> M[VerneMQ] --> B[DEALIoT]
  B --> K[Kafka] --> C[DEALData] --> P[(PostgreSQL 19)]
  O["Opérateur"] --> G[APISIX]
  G --> U[DEALInterface]
  G --> H[DEALHost]
  G --> R["Registre DEALIoT"]
  G --> C
```

| Besoin | Environnement et résultat |
| --- | --- |
| [Suivre une mesure](docs/fr/10-start.md) | **A · Pile compacte** dans [compose.yaml](compose.yaml). Accéder aux quatre composants via APISIX et vérifier la persistance GPS et Sensor. |
| [Traiter un flux](docs/fr/14-stream.md) | **B · DEALIoT** dans [components/DEALIoT](components/DEALIoT/README.md). Suivre les événements Kafka, lire les rejets et vérifier les points de contrôle de Flink dans [RustFS](docs/fr/13-rustfs.md). |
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

Ouvrez [l’interface locale](http://127.0.0.1:8080/). Le port est défini par `ARCHIDEAL_HTTP_PORT` dans `.env`. Le test vérifie les révisions d’un appareil, le rejet des écritures périmées, la lecture autorisée des mesures et le rejeu GPS. La dernière ligne doit contenir `ArchiDEAL end-to-end smoke test passed`.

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
