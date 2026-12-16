# IoARR · Internet of Animal Raising Research

[English](README.md) · [Français](README.fr.md) · **Deutsch** · [Nederlands](README.nl.md) · [Español](README.es.md) · [Português](README.pt.md)

[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-IoARR-006451)](https://smartappli.github.io/IoARR/) [![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![Architecture Smoke](https://github.com/Smartappli/IoARR/actions/workflows/architecture-smoke.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/architecture-smoke.yml) [![Security](https://github.com/Smartappli/IoARR/actions/workflows/security.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/security.yml) [![Production manifests](https://github.com/Smartappli/IoARR/actions/workflows/production-manifests.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/production-manifests.yml) [![Release images](https://github.com/Smartappli/IoARR/actions/workflows/release-images.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/release-images.yml)

[![PostgreSQL 19.0](https://img.shields.io/badge/PostgreSQL-19.0-336791)](compose.yaml) [![Kafka 4.4.0](https://img.shields.io/badge/Kafka-4.4.0-252F3E)](compose.yaml) [![APISIX 3.21.0](https://img.shields.io/badge/APISIX-3.21.0-D53742)](deploy/apisix-runtime/Dockerfile) [![Flink 2.2.2](https://img.shields.io/badge/Flink-2.2.2-B72860)](components/IoARRIoT/docker-compose.yml) [![RustFS 1.0.7](https://img.shields.io/badge/RustFS-1.0.7-007863)](components/IoARRIoT/docker-compose.yml) [![License AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-555E78)](LICENSE)

Mit IoARR können Forschungsteams in der Tierhaltung eine Messung vom Feld bis zur Datenbank verfolgen. [IoARRIoT](components/IoARRIoT/README.de.md) empfängt die MQTT-Nachrichten und [IoARRData](components/IoARRData/README.de.md) speichert die Messwerte. In [IoARRInterface](components/IoARRInterface/README.de.md) können Sie einen Geräteeintrag prüfen oder die in [IoARRHost](components/IoARRHost/README.de.md) erfassten Module ansehen.

Eine Messstation sendet ihre Position und eine Temperatur von **21,5 °C**. Nach einem Verbindungsabbruch sendet sie dieselbe Position erneut. **Wie viele Messwerte sollte PostgreSQL speichern?** [Probieren Sie die erste Übung aus](https://smartappli.github.io/IoARR/lab.html#de/30-replay) oder [senden Sie die Nachrichten lokal](docs/de/12-events.md).

## Im Browser beginnen

Das [Online-Handbuch](https://smartappli.github.io/IoARR/de/) enthält sieben Anleitungen, drei einstündige Workshops und sechs [interaktive Übungen](https://smartappli.github.io/IoARR/lab.html#de/30-replay). Für alle 18 Aufgaben erhalten Sie sofort eine Rückmeldung. Beim Sprachwechsel bleiben Ihre Antworten erhalten. Laden Sie Ihr Protokoll im Markdown-Format herunter, bevor Sie die Seite neu laden oder den Tab schließen.

| Online-Handbuch | Interaktive Übungen | Anleitung | Workshop | Markdown |
| --- | --- | --- | --- | --- |
| [English](https://smartappli.github.io/IoARR/en/) | [Interactive labs](https://smartappli.github.io/IoARR/lab.html#en/30-replay) | [First visit](docs/en/10-start.md) | [Field workshop](docs/en/20-field.md) | [EN](docs/en/README.md) |
| [Français](https://smartappli.github.io/IoARR/fr/) | [TP interactifs](https://smartappli.github.io/IoARR/lab.html#fr/30-replay) | [Première visite](docs/fr/10-start.md) | [Atelier terrain](docs/fr/20-field.md) | [FR](docs/fr/README.md) |
| [Deutsch](https://smartappli.github.io/IoARR/de/) | [Interaktive Übungen](https://smartappli.github.io/IoARR/lab.html#de/30-replay) | [Einstieg](docs/de/10-start.md) | [Feldworkshop](docs/de/20-field.md) | [DE](docs/de/README.md) |
| [Nederlands](https://smartappli.github.io/IoARR/nl/) | [Interactieve practica](https://smartappli.github.io/IoARR/lab.html#nl/30-replay) | [Eerste bezoek](docs/nl/10-start.md) | [Veldworkshop](docs/nl/20-field.md) | [NL](docs/nl/README.md) |
| [Español](https://smartappli.github.io/IoARR/es/) | [Prácticas interactivas](https://smartappli.github.io/IoARR/lab.html#es/30-replay) | [Primera visita](docs/es/10-start.md) | [Taller de campo](docs/es/20-field.md) | [ES](docs/es/README.md) |
| [Português](https://smartappli.github.io/IoARR/pt/) | [Exercícios interativos](https://smartappli.github.io/IoARR/lab.html#pt/30-replay) | [Primeira visita](docs/pt/10-start.md) | [Workshop de campo](docs/pt/20-field.md) | [PT](docs/pt/README.md) |

### Offline arbeiten

Öffnen Sie den letzten erfolgreichen Lauf von [Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml?query=branch%3Amain) und laden Sie das Artefakt `IoARR-handbook` herunter. Entpacken Sie das gesamte Archiv und öffnen Sie `index.html`. Das Paket enthält alle sechs Sprachfassungen, die Diagramme und die Übungen. Für den Download müssen Sie sich eventuell bei GitHub anmelden.

Wenn Sie das Repository bereits lokal haben, öffnen Sie [`docs/index.html`](docs/index.html#de/30-replay) im Browser. Die [Aufgabenblätter](docs/de/README.md) lassen sich auch ohne JavaScript lesen.

## Eine Umgebung auswählen

```mermaid
flowchart LR
  D["Messstation B17"] --> M[VerneMQ] --> B[IoARRIoT]
  B --> K[Kafka] --> C[IoARRData] --> P[(PostgreSQL 19)]
  O["Bedienpersonal"] --> G[APISIX]
  G --> U[IoARRInterface]
  G --> H[IoARRHost]
  G --> R["IoARRIoT-Register"]
  G --> C
```

| Ziel | Umgebung und erwartetes Ergebnis |
| --- | --- |
| [Einen Messwert verfolgen](docs/de/10-start.md) | **A · Kompakte Umgebung** in [compose.yaml](compose.yaml). Über APISIX auf alle vier Komponenten zugreifen und prüfen, ob die Dienste GPS und Sensor die Messwerte speichern. |
| [Einen Datenstrom verarbeiten](docs/de/14-stream.md) | **B · IoARRIoT** in [components/IoARRIoT](components/IoARRIoT/README.de.md). Kafka-Ereignisse verfolgen, abgewiesene Nachrichten untersuchen und die Flink-Checkpoints in [RustFS](docs/de/13-rustfs.md) prüfen. |
| [Die Produktionsumgebung prüfen](docs/de/15-render.md) | **C · Kubernetes** in [deploy/kubernetes](deploy/kubernetes/README.md). Manifeste erzeugen, Netzwerkgrenzen prüfen und die Ergebnisse der Wiederherstellungstests dokumentieren. |

## Die kompakte Umgebung lokal starten

Führen Sie die folgenden Befehle im Stammverzeichnis des Repositorys aus. Sie benötigen Bash, Docker Compose ab Version 2, Python ab Version 3.12, PyYAML, Make und OpenSSL. Die [Anleitung](docs/de/10-start.md) erklärt, wie Sie Python einrichten. Eine vorhandene `.env`-Datei bleibt beim Start erhalten.

```bash
test -f .env || make bootstrap
make config
make validate
make up
make ps
make smoke
```

Öffnen Sie die [lokale Weboberfläche](http://127.0.0.1:8080/). Die Einstellung `IOARR_HTTP_PORT` in `.env` legt den Port fest. Der Test prüft die Geräteversionen, das Zurückweisen veralteter Schreibvorgänge, den erlaubten Lesezugriff auf Messwerte und die erneute Zustellung eines GPS-Ereignisses. In der letzten Zeile sollte `IoARR end-to-end smoke test passed` stehen.

```bash
make logs
# Ctrl+C
make down
```

Beim Beenden bleiben die Volumes erhalten. Die kompakte Umgebung dient der Entwicklung. Die private Kubernetes-Umgebung ist für das Betriebsteam einer einzelnen Organisation vorgesehen und unterliegt den [Freigabekriterien](docs/production-readiness.md). Das TimescaleDB-Image in Umgebung B verwendet einen Entwicklungsstand für PostgreSQL 19.

## Weiterführende Informationen

- [Handbuch, Anleitungen, Workshops und Betriebsverfahren](docs/README.md)
- [Schnittstellen und Zuständigkeiten](docs/architecture.md) · [Herkunft der Komponenten](sources.lock.json) · [Release-Prüfung](docs/supply-chain.md)
- [Überwachung](docs/de/04-operations.md) · [Wiederherstellung](docs/de/41-recovery.md) · [Fehlersuche](docs/de/42-troubleshooting.md)
- [Einen Entwicklungs-VPS aktualisieren](deploy/vps/README.md)

Für das Repository und die vier Komponenten gilt die [AGPL-3.0](LICENSE). Für Abhängigkeiten von Drittanbietern gelten die jeweiligen Lizenzen.
