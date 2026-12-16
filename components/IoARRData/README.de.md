# IoARRData

[English](README.md) · [Français](README.fr.md) · **Deutsch** · [Nederlands](README.nl.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![GitHub Pages](https://img.shields.io/badge/docs-IoARR-006451)](https://smartappli.github.io/IoARR/)

[IoARR](../../README.de.md) · [Handbuch](https://smartappli.github.io/IoARR/de/) · [Interaktive Übungen](https://smartappli.github.io/IoARR/lab.html#de/30-replay)

Wo suchen Sie nach einem fehlenden Messwert? Der Datentyp führt Sie zum passenden Dienst. IoARRData besteht aus drei unabhängigen Django-Diensten mit jeweils eigener PostgreSQL-Datenbank in Docker. Die Tabelle zeigt den lokalen Port für jeden Dienst.

| Schicht | Lokaler Port | PostgreSQL | Daten |
| --- | ---: | --- | --- |
| `core_layer` | `7000` | `core-db` | Projekte, Mitglieder, beobachtete Objekte und Experimente |
| `gps_layer` | `7001` | `gps-db` | GPS-Geräte, Rohdaten, verarbeitete Positionen und WildFi-Ereignisse (`raw.gps`) |
| `sensor_layer` | `7002` | `sensor-db` | Allgemeine Sensoren, Messwerte und WildFi-Ereignisse (`raw.sensor`) |

## Architektur

GPS und Sensor referenzieren beobachtete Objekte über die von Core verwaltete UUID `observed_object_id`. Es gibt keine datenbankübergreifenden Fremdschlüssel. [IoARRHost](../IoARRHost/README.de.md) veröffentlicht die Routen über APISIX.

Senden Sie WildFi-Ereignisse per HTTP an `/api/ingest/wildfi/...` oder lesen Sie JSON direkt aus [IoARRIoT](../IoARRIoT/README.de.md) mit dem Django-Befehl `consume_ioarriot_kafka`. Beide Wege nutzen dieselbe idempotente Verarbeitung.

| Kafka | Verarbeitungsdienst | Django-Modell |
| --- | --- | --- |
| `raw.gps` | `gps-ioarriot-consumer` | `gps_data.GPSFix` |
| `raw.sensor` | `sensor-ioarriot-consumer` | `sensor_data.DecodedSensorEvent` |

Beide Tabellen speichern die dekodierten Nutzdaten, Transportmetadaten und folgende Felder.

- IoARRIoT — `device_id`, `timestamp`, `source`, `mqtt_topic`, `ingested_at`
- Idempotenz — `event_id`, `payload_hash`

## Voraussetzungen

- Python `>=3.14`
- Docker Engine + Docker Compose (lokales PostgreSQL)
- PowerShell

## Lokale Installation

Führen Sie die Befehle in `components/IoARRData` aus.

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r core_layer\requirements.txt
.\.venv\Scripts\python.exe -m pip install -r gps_layer\requirements.txt
.\.venv\Scripts\python.exe -m pip install -r sensor_layer\requirements.txt
.\.venv\Scripts\python.exe -m pip install pytest pytest-django pytest-cov
```

[`pyproject.toml`](pyproject.toml) enthält ebenfalls die Zielversionen. Eine editierbare Installation erfordert eine explizite Paketkonfiguration für die drei Schichten.

## Lokale Prüfungen

Nach der Installation in `.venv` kompiliert das Skript den Code, prüft Django, erkennt fehlende Migrationen und führt Tests aus. Der zweite Befehl prüft nur GPS.

```powershell
.\scripts\validate.ps1
```

```powershell
.\scripts\validate.ps1 -Layer gps
```

Manuelle Prüfungen für alle drei Schichten

```powershell
.\.venv\Scripts\python.exe -m compileall -q core_layer gps_layer sensor_layer
cd core_layer; ..\.venv\Scripts\python.exe manage.py check; ..\.venv\Scripts\python.exe -m pytest . --ds=core.settings -q
cd ..\gps_layer; ..\.venv\Scripts\python.exe manage.py check; ..\.venv\Scripts\python.exe -m pytest . --ds=gps.settings -q
cd ..\sensor_layer; ..\.venv\Scripts\python.exe manage.py check; ..\.venv\Scripts\python.exe -m pytest . --ds=sensor.settings -q
cd ..
```

Wenden Sie Migrationen an und legen Sie einen lokalen Administrator für Core an. Passen Sie bei Bedarf Verzeichnis und Einstellungen für `gps_layer` oder `sensor_layer` an.

```powershell
cd core_layer
..\.venv\Scripts\python.exe manage.py migrate
..\.venv\Scripts\python.exe manage.py createsuperuser
cd ..
```

## Betrieb mit PostgreSQL

Kopieren Sie die Vorlage, falls `.env` noch fehlt.

```powershell
Copy-Item .env.example .env
```

Tragen Sie vor dem Start die Django-Schlüssel, PostgreSQL-Passwörter und `IOARRDATA_INGEST_TOKEN` ein.

```powershell
docker compose up --build
```

### Zustand und Überwachung

- `GET http://localhost:7000/health/live/`
- `GET http://localhost:7000/health/ready/`
- `GET http://localhost:7000/metrics/`
- `GET http://localhost:7001/health/live/`
- `GET http://localhost:7001/health/ready/`
- `GET http://localhost:7001/metrics/`
- `GET http://localhost:7002/health/live/`
- `GET http://localhost:7002/health/ready/`
- `GET http://localhost:7002/metrics/`

### Verwaltung der Forschungsdaten

- `GET/POST http://localhost:7000/api/experiments/` · `GET/PATCH/DELETE http://localhost:7000/api/experiments/{uuid}/`
  Verknüpfen Sie ein Experiment mit einem Core-Projekt und vorhandenen Beobachtungsobjekten.
- `GET/POST http://localhost:7002/api/sensors/` · `GET/PATCH/DELETE http://localhost:7002/api/sensors/{uuid}/`
  Metadaten allgemeiner Sensoren (`code`, `vendor`, `model`).
- `GET/POST http://localhost:7001/api/gps-sensors/` · `GET/PATCH/DELETE http://localhost:7001/api/gps-sensors/{uuid}/`
  Metadaten der GPS-Sensoren (`code`, Kaufdatum, Frequenz, Anbieter, Modell, SIM-Karte und Aktivierungsstatus).

Diese Routen erfordern in der Entwicklung Django-Staff-Rechte, in Produktion die OIDC-Administratorgruppe. Das Löschen eines Sensors mit verknüpften Messwerten, Positionen oder Beobachtungsobjekten liefert `409 Conflict`. Forschungsdaten werden nie automatisch mitgelöscht.

### WildFi

- `GET http://localhost:7001/api/wildfi/gps/`
- `POST http://localhost:7001/api/ingest/wildfi/gps/`
- `POST http://localhost:7001/api/ingest/wildfi/gps/batch/`
- `GET http://localhost:7002/api/wildfi/sensor/`
- `POST http://localhost:7002/api/ingest/wildfi/sensor/`
- `POST http://localhost:7002/api/ingest/wildfi/sensor/batch/`

Setzen Sie `IOARRDATA_INGEST_TOKEN` für Docker lokal und senden Sie den Wert bei der Erfassung im Header `X-IOARRDATA-INGEST-TOKEN`. Das Token gewährt weder Lese- noch Verwaltungsrechte.

Für Verwaltung und WildFi-Listen kann lokales Personal eine DRF-Sitzung oder Basic verwenden. Die OIDC-Introspektion prüft Tokenaktivität, Aussteller, Zielgruppe, stabiles Subjekt und Administratorgruppe, ohne einen Benutzer zu speichern. Stellen Sie die Client-Zugangsdaten über eine Geheimnisverwaltung bereit.

- `IOARRDATA_OIDC_INTROSPECTION_URL`, `IOARRDATA_OIDC_ISSUER`, `IOARRDATA_OIDC_AUDIENCE`
- `IOARRDATA_OIDC_CLIENT_ID`, `IOARRDATA_OIDC_CLIENT_SECRET`
- `IOARRDATA_OIDC_GROUPS_CLAIM`, `IOARRDATA_OIDC_READ_GROUPS`, `IOARRDATA_OIDC_ADMIN_GROUPS`, `IOARRDATA_OIDC_TIMEOUT_SECONDS`

Lese- und Administratorgruppen müssen verschieden und belegt sein. Leserechte allein reichen für wissenschaftliche Endpunkte nicht aus. Fehlende oder widersprüchliche OIDC-Einstellungen sperren Bearer-Anfragen.

### Kafka

Starten Sie beide Consumer mit dem IoARRIoT-Profil.

```powershell
docker compose --profile ioarriot up --build
```

- `IOARRDATA_KAFKA_BOOTSTRAP_SERVERS` — Standardwert `kafka1:9092,kafka2:9092,kafka3:9092`.
- `IOARRDATA_KAFKA_SECURITY_PROTOCOL=SASL_SSL` — Für sichere Cluster finden Sie SASL-Zugangsdaten und Zertifikatspfade als Vorlage in [`.env.example`](.env.example). Ersatzwerte — IoARRIoT `KAFKA_*`.

In Kubernetes nutzt jeder Worker intern Port `9100`.

- `/healthz` — nur Prozessstatus.
- `/readyz` — erfolgreicher aktueller Kafka-Abruf und erreichbare Datenbank.
- `/metrics` — Ergebnisse, Abruf-, Commit- und Datenbankfehler, Histogramme der Schreibdauer und des Ereignisalters beim ersten Speichern. Einzige Labels — `service`, `result`.
- Einstellungen — `IOARRDATA_CONSUMER_METRICS_PORT`, `IOARRDATA_CONSUMER_STALE_AFTER_SECONDS`, `IOARRDATA_CONSUMER_DATABASE_CHECK_INTERVAL_SECONDS`.

Ein Replikat ohne Partition kann bei einem rollierenden Update bereit bleiben. Der Kapazitätsalarm erkennt über `ioarrdata_consumer_kafka_assigned`, wenn kein Replikat eine Partition hat.

## Verträge für die Datenerfassung

### `raw.gps`

```json
{
  "event_id": "gps-event-1",
  "device_id": "wildfi-17",
  "timestamp": "2026-05-24T12:30:00Z",
  "source": "wildfi-mqtt",
  "mqtt_topic": "wildfi/wildfi-17/gps",
  "latitude": 50.6333,
  "longitude": 5.5667,
  "altitude_m": 121.5,
  "speed_m_s": 1.8,
  "heading_deg": 84.5,
  "payload": {
    "fix": 3,
    "hdop": 0.9
  }
}
```

### `raw.sensor`

```json
{
  "event_id": "sensor-event-1",
  "device_id": "wildfi-17",
  "timestamp": "2026-05-24T12:30:00Z",
  "source": "wildfi-mqtt",
  "mqtt_topic": "wildfi/wildfi-17/sensor",
  "payload": {
    "sensor_type": "temperature",
    "value": 18.5,
    "unit": "C"
  }
}
```

Stapelverarbeitung akzeptiert ein JSON-Array oder `{"events": [...]}`.

| IoARRIoT | Gespeicherte Felder |
| --- | --- |
| `altitude_m`, `speed_m_s`, `heading_deg` | `altitude`, `speed`, `heading` |
| Zulässige Aliasse | `alt`, `course`, `lat`, `lon`, `lng` |

Für `raw.sensor` ermittelt IoARRData `sensor_type` in dieser Reihenfolge.

1. `sensor_type` (oberste Ebene)
2. `payload.sensor_type`
3. `payload.type`
4. Bekannte Endung von `mqtt_topic` (`imu`, `environment`, `proximity`, `movement`, `metadata`, …)
5. Ableitung aus den Schlüsseln der Nutzdaten

| HTTP | Bedeutung |
| --- | --- |
| `201 Created` | Ereignis eingefügt |
| `200 OK` | Bekanntes Ereignis oder verarbeiteter Stapel |
| `400 Bad Request` | Ungültige Nutzdaten. `detail` nennt nach Möglichkeit das Feld. |
| `403 Forbidden` | Ungültiges Erfassungstoken |

Das Paar `source` + `event_id` verhindert doppelte Einträge. Fehlt die Ereignis-ID, berechnet der Dienst aus dem Inhalt einen stabilen `payload_hash`.

Die Produktionsprüfung verlangt für jedes Topic `min.insync.replicas >= 2` und `unclean.leader.election.enable=false`. Das Kafka-Konto des Jobs braucht nur Metadatenzugriff sowie `Describe`, `DescribeConfigs`. Erteilen Sie keine Schreibrechte oder Rechte zum Ändern von Topics.

## Ereignisse lesen

Das Personal kann nach Gerät und Zeitraum filtern. [IoARRInterface](../IoARRInterface/README.de.md) ruft die 20 neuesten Ergebnisse mit `summary=true` ab.

```powershell
Invoke-RestMethod "http://localhost:7001/api/wildfi/gps/?device_id=wildfi-17&from=2026-05-24T12:00:00Z&to=2026-05-24T13:00:00Z&limit=20&summary=true"
Invoke-RestMethod "http://localhost:7002/api/wildfi/sensor/?device_id=wildfi-17&sensor_type=temperature&from=2026-05-24T12:00:00Z&to=2026-05-24T13:00:00Z&limit=20&summary=true"
```

- GPS — `id`, `device_id`, `observed_object_id`, `timestamp`, `latitude`, `longitude`
- Sensor — `id`, `device_id`, `observed_object_id`, `timestamp`, `sensor_type`

Der Server lässt `payload`, Transportmetadaten und weitere Details in der Kurzfassung weg. Ohne `summary=true` erhalten Sie mit denselben Rechten den vollständigen Eintrag.

## Grenzen der Verwaltung

Die APIs verwalten Experimentzuordnungen und Sensormetadaten. Karten, Massenimport oder -erfassung sowie Routing- und Aufbewahrungseinstellungen fehlen. Zugriffslisten in IoARRInterface regeln nur die Sichtbarkeit im IoARRHost-Katalog. Sie bieten weder IoARRData-Speicher noch Rechte pro GPS- oder Sensor-Ereignis.

## Abgesichertes Compose-Profil

Verwenden Sie dieses Profil lokal oder im Staging. Die Produktionsumgebung wird aus `deploy/kubernetes/` im [IoARR-Stammverzeichnis](../../docs/deployment.md) bereitgestellt. Übergeben Sie für Kafka-Tests die Variablen aus `.env.example` vor dem Start über die Geheimnisverwaltung an Compose.

```powershell
docker compose -f docker-compose.yml -f docker-compose.prod.yml --profile ioarriot up --build
```

### Erforderliche Variablen

- `CORE_DJANGO_SECRET_KEY`, `GPS_DJANGO_SECRET_KEY`, `SENSOR_DJANGO_SECRET_KEY`
- `CORE_DJANGO_ALLOWED_HOSTS`, `GPS_DJANGO_ALLOWED_HOSTS`, `SENSOR_DJANGO_ALLOWED_HOSTS`
- `CORE_DATABASE_HOST`, `GPS_DATABASE_HOST`, `SENSOR_DATABASE_HOST`
- `CORE_DATABASE_USER`, `GPS_DATABASE_USER`, `SENSOR_DATABASE_USER`
- `CORE_DATABASE_PASSWORD`, `GPS_DATABASE_PASSWORD`, `SENSOR_DATABASE_PASSWORD`
- `DATABASE_SSLMODE=verify-full`, `DATABASE_SSLROOTCERT_SOURCE` (Pfad zur PostgreSQL-CA)
- `IOARRDATA_INGEST_TOKEN` (GPS, Sensor)
- `IOARRDATA_KAFKA_BOOTSTRAP_SERVERS`, `IOARRDATA_KAFKA_SASL_USERNAME`, `IOARRDATA_KAFKA_SASL_PASSWORD`, `IOARRDATA_KAFKA_SSL_CAFILE_SOURCE`

Die Container führen vor Migrationen `python manage.py check --deploy` aus. Sie verlangen HTTPS, HSTS, PostgreSQL-Zertifikats- und Hostnamenprüfung sowie Erfassungstoken für GPS und Sensor. `docker-compose.prod.yml` bindet beide CA-Zertifikate unter `/run/secrets` schreibgeschützt ein und erzwingt `SASL_SSL`, Kafka-Hostnamenprüfung und ausgefüllte SASL-Zugangsdaten. Produktionspasswörter gehören weder in `.env` noch in Git.

### Optionale Variablen und Standardwerte

- `CORE_DATABASE_NAME`, `GPS_DATABASE_NAME`, `SENSOR_DATABASE_NAME`
- `IOARRDATA_KAFKA_AUTO_OFFSET_RESET`, `IOARRDATA_KAFKA_MAX_RECORDS`, `IOARRDATA_KAFKA_POLL_TIMEOUT_MS`
- `IOARRDATA_KAFKA_SASL_MECHANISM` → `SCRAM-SHA-512`
- `IOARRDATA_KAFKA_SSL_CERTFILE`, `IOARRDATA_KAFKA_SSL_KEYFILE` (optionales Client-TLS außerhalb des Standardprofils)
- `IOARRDATA_GPS_KAFKA_TOPIC`, `IOARRDATA_GPS_KAFKA_GROUP_ID`, `IOARRDATA_SENSOR_KAFKA_TOPIC`, `IOARRDATA_SENSOR_KAFKA_GROUP_ID`
- `SENTRY_DSN`, `SENTRY_ENVIRONMENT`, `SENTRY_TRACES_SAMPLE_RATE`, `SENTRY_SEND_DEFAULT_PII`
- `DJANGO_SECURE_SSL_REDIRECT`, `DJANGO_SECURE_HSTS_INCLUDE_SUBDOMAINS`, `DJANGO_SECURE_HSTS_PRELOAD` → `true`
- `DJANGO_SECURE_HSTS_SECONDS` → `31536000`

In Produktion gilt `DJANGO_DEBUG=false`. Ungültige Werte verhindern den Start.

- `DATABASE_CONN_MAX_AGE`, `DJANGO_SECURE_HSTS_SECONDS` — nichtnegative ganze Zahlen.
- `SENTRY_TRACES_SAMPLE_RATE` — `0` ≤ Rate ≤ `1`.

## Betrieb

- `/metrics/` — Prometheus-kompatible Metriken.
- Wenden Sie Migrationen pro Schicht an, bevor Sie Verkehr zulassen.
- Verwenden Sie lokal die leere Vorlage `.env.example`. Übergeben Sie Produktionsgeheimnisse ohne dauerhafte Dateien.
- `docker-compose.dev.yml`, `docker-compose.staging.yml` — leer, keine Überschreibungen.
