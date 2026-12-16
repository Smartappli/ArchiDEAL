# IoARR · Guide d’utilisation et de formation

**Internet of Animal Raising Research**

[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-IoARR-006451)](https://smartappli.github.io/IoARR/fr/) [![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![Architecture Smoke](https://github.com/Smartappli/IoARR/actions/workflows/architecture-smoke.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/architecture-smoke.yml) [![Security](https://github.com/Smartappli/IoARR/actions/workflows/security.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/security.yml) [![Production manifests](https://github.com/Smartappli/IoARR/actions/workflows/production-manifests.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/production-manifests.yml) [![Release images](https://github.com/Smartappli/IoARR/actions/workflows/release-images.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/release-images.yml)

[![PostgreSQL 19.0](https://img.shields.io/badge/PostgreSQL-19.0-336791)](../../compose.yaml) [![Kafka 4.4.0](https://img.shields.io/badge/Kafka-4.4.0-252F3E)](../../compose.yaml) [![APISIX 3.21.0](https://img.shields.io/badge/APISIX-3.21.0-D53742)](../../deploy/apisix-runtime/Dockerfile) [![Flink 2.2.2](https://img.shields.io/badge/Flink-2.2.2-B72860)](../../components/IoARRIoT/docker-compose.yml) [![RustFS 1.0.7](https://img.shields.io/badge/RustFS-1.0.7-007863)](../../components/IoARRIoT/docker-compose.yml) [![License AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-555E78)](../../LICENSE)

**Français** · [English](../en/README.md) · [Deutsch](../de/README.md) · [Nederlands](../nl/README.md) · [Español](../es/README.md) · [Português](../pt/README.md)

[Laboratoire interactif](../index.html#fr/30-replay)

IoARR relie des appareils MQTT à des services de données et à une interface web. Le fil conducteur de ce guide est une station fictive qui envoie une position GPS et une température. Suivez une mesure depuis le capteur jusqu’à sa lecture dans PostgreSQL.

[GitHub Actions](https://github.com/Smartappli/IoARR/actions/workflows/components.yml?query=branch%3Amain) · Pour lire ce guide hors ligne, ouvrez une exécution réussie, téléchargez `IoARR-handbook`, extrayez le ZIP et ouvrez `index.html`.

## Parcours conseillés

- **Première utilisation** · Lisez le manuel d’architecture, lancez la pile compacte et enregistrez une station. Prévoyez du temps pour la première compilation des images.
- **Intégration** · Publiez les deux mesures, vérifiez le rejeu, puis étudiez les erreurs de contrat dans IoARRIoT.
- **Exploitation** · Préparez un rendu Kubernetes hors ligne, attribuez les alertes et réalisez l’atelier de reprise. Tous les exercices utilisent des données fictives.

Les liens de langue en tête de chaque page ouvrent la même leçon. Copiez les blocs Bash dans un terminal ouvert à la racine du dépôt, sauf indication contraire. Les durées sont indicatives et excluent les téléchargements.

## Manuel

- [Où passe une mesure de température ?](01-architecture.md)
- [Identité, validation et persistance](02-contracts.md)
- [Accès, routes et isolation](03-access.md)
- [Superviser du navigateur à PostgreSQL](04-operations.md)
- [Préparer une décision de mise en service](05-production.md)
- [Utiliser la console opérateur](06-interface.md)

## Tutoriels guidés

- [Première visite en local](10-start.md)
- [Enregistrer un appareil sans écraser une modification](11-registry.md)
- [Publier une position et une température](12-events.md)
- [Retrouver la version précédente d’un objet](13-rustfs.md)
- [Suivre un traitement Flink jusqu’au stockage](14-stream.md)
- [Examiner Kubernetes sans rien déployer](15-render.md)
- [Intégrer une source GPS par HTTP](16-http.md)

## Ateliers en équipe

- [Atelier · Réception d’une station de terrain](20-field.md)
- [Atelier · Enquêter sur une caméra muette](21-streaming.md)
- [Atelier · Décider de la reprise après une panne](22-recovery.md)

## Travaux pratiques corrigés

- [TP 1 · Combien de relevés ?](30-replay.md)
- [TP 2 · Diagnostiquer un conflit](31-revisions.md)
- [TP 3 · Restaurer une version](32-storage.md)
- [TP 4 · Calculer un budget d’erreurs](33-budget.md)
- [TP 5 · Mesurer la fraîcheur](34-lag.md)
- [TP 6 · Choisir un point de reprise](35-release.md)

## Référence

- [Paramètres, versions et commandes](40-config.md)
- [Sauvegarde et reprise](41-recovery.md)
- [Dépanner par symptôme](42-troubleshooting.md)
- [Réagir aux 25 alertes Kubernetes](43-alerts.md)

## Sources techniques

[IoARRIoT](../../components/IoARRIoT/README.md) · [IoARRHost](../../components/IoARRHost/README.md) · [IoARRData](../../components/IoARRData/README.md) · [IoARRInterface](../../components/IoARRInterface/README.md) · [Kubernetes](../../deploy/kubernetes/README.md)
