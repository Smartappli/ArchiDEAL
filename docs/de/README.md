# IoARR · Benutzer- und Schulungshandbuch

**Internet of Animal Raising Research**

[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-IoARR-006451)](https://smartappli.github.io/IoARR/de/) [![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![Architecture Smoke](https://github.com/Smartappli/IoARR/actions/workflows/architecture-smoke.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/architecture-smoke.yml) [![Security](https://github.com/Smartappli/IoARR/actions/workflows/security.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/security.yml) [![Production manifests](https://github.com/Smartappli/IoARR/actions/workflows/production-manifests.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/production-manifests.yml) [![Release images](https://github.com/Smartappli/IoARR/actions/workflows/release-images.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/release-images.yml)

[![PostgreSQL 19.0](https://img.shields.io/badge/PostgreSQL-19.0-336791)](../../compose.yaml) [![Kafka 4.4.0](https://img.shields.io/badge/Kafka-4.4.0-252F3E)](../../compose.yaml) [![APISIX 3.21.0](https://img.shields.io/badge/APISIX-3.21.0-D53742)](../../deploy/apisix-runtime/Dockerfile) [![Flink 2.2.2](https://img.shields.io/badge/Flink-2.2.2-B72860)](../../components/IoARRIoT/docker-compose.yml) [![RustFS 1.0.7](https://img.shields.io/badge/RustFS-1.0.7-007863)](../../components/IoARRIoT/docker-compose.yml) [![License AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-555E78)](../../LICENSE)

[Français](../fr/README.md) · [English](../en/README.md) · **Deutsch** · [Nederlands](../nl/README.md) · [Español](../es/README.md) · [Português](../pt/README.md)

[Interaktives Labor](../index.html#de/30-replay)

Um 9 Uhr meldet die Station B17 ihre GPS-Position und eine Temperatur von 21,5 °C. Die Verbindung bricht ab. Danach sendet B17 die Position erneut. Wie viele Messwerte erwarten Sie in der Datenbank, zwei oder drei? [Probieren Sie es im Browser aus](../index.html#de/30-replay). Anschließend können Sie die Messwerte auf Ihrem Rechner von MQTT bis PostgreSQL verfolgen.

[GitHub Actions](https://github.com/Smartappli/IoARR/actions/workflows/components.yml?query=branch%3Amain) · Wählen Sie zum Offline-Lesen einen erfolgreichen Lauf aus, laden Sie `IoARR-handbook` herunter, entpacken Sie das ZIP-Archiv und öffnen Sie `index.html`.

## Was möchten Sie ausprobieren?

- **IoARR kennenlernen.** [Verfolgen Sie einen Messwert](01-architecture.md), [starten Sie die vier Komponenten](10-start.md) und [registrieren Sie eine Station](11-registry.md). Planen Sie für den ersten Image-Build etwas mehr Zeit ein.
- **Daten prüfen.** [Senden Sie zwei Messwerte](12-events.md), wiederholen Sie einen davon und [untersuchen Sie eine abgewiesene Kameranachricht](21-streaming.md).
- **Den Ernstfall üben.** [Prüfen Sie die Kubernetes-Ressourcen lokal](15-render.md), [gehen Sie die Alarme durch](43-alerts.md) und [entscheiden Sie, wann Schreibzugriffe wieder möglich sind](22-recovery.md). Alle Übungen verwenden fiktive Daten.

Die Sprachlinks oben öffnen dieselbe Lektion. Führen Sie Bash-Blöcke im Stammverzeichnis des Repositorys aus, sofern nichts anderes angegeben ist. Zeitangaben sind Schätzungen ohne Downloads.

## Handbuch

- [Welchen Weg nimmt ein Temperaturmesswert?](01-architecture.md)
- [Identität, Prüfung und Speicherung](02-contracts.md)
- [Zugriff, Routen und Isolation](03-access.md)
- [Überwachung vom Browser bis PostgreSQL](04-operations.md)
- [Produktionsfreigabe vorbereiten](05-production.md)
- [Bedienkonsole verwenden](06-interface.md)

## Anleitungen

- [Erster lokaler Start](10-start.md)
- [Gerät ohne Änderungsverlust registrieren](11-registry.md)
- [Position und Temperatur senden](12-events.md)
- [Frühere Objektversion abrufen](13-rustfs.md)
- [Einen Flink-Job bis zum Speicher verfolgen](14-stream.md)
- [Kubernetes ohne Bereitstellung prüfen](15-render.md)
- [GPS-Quelle per HTTP anbinden](16-http.md)

## Teamworkshops

- [Workshop · Feldstation abnehmen](20-field.md)
- [Workshop · Stumme Kamera untersuchen](21-streaming.md)
- [Workshop · Wiederanlauf freigeben](22-recovery.md)

## Übungen mit Lösungen

- [Übung 1 · Wie viele Messwerte?](30-replay.md)
- [Übung 2 · Konflikt erkennen](31-revisions.md)
- [Übung 3 · Version wiederherstellen](32-storage.md)
- [Übung 4 · Fehlerbudget berechnen](33-budget.md)
- [Übung 5 · Aktualität messen](34-lag.md)
- [Übung 6 · Wiederherstellungspunkt wählen](35-release.md)

## Nachschlagewerk

- [Einstellungen, Versionen und Befehle](40-config.md)
- [Sicherung und Wiederherstellung](41-recovery.md)
- [Fehlersuche nach Symptom](42-troubleshooting.md)
- [Auf die 25 Kubernetes-Alarme reagieren](43-alerts.md)

## Technische Quellen

[IoARRIoT](../../components/IoARRIoT/README.de.md) · [IoARRHost](../../components/IoARRHost/README.de.md) · [IoARRData](../../components/IoARRData/README.de.md) · [IoARRInterface](../../components/IoARRInterface/README.de.md) · [Kubernetes](../../deploy/kubernetes/README.md)
