# IoARRData

[English](README.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Nederlands** · [Español](README.es.md) · [Português](README.pt.md)

[![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![GitHub Pages](https://img.shields.io/badge/docs-IoARR-006451)](https://smartappli.github.io/IoARR/)

[IoARR](../../README.nl.md) · [Handleiding](https://smartappli.github.io/IoARR/nl/) · [Interactieve practica](https://smartappli.github.io/IoARR/lab.html#nl/30-replay)

Waar zoekt u een ontbrekende meting? Het soort gegevens bepaalt welke dienst u moet raadplegen. IoARRData bestaat uit drie onafhankelijke Django-diensten, elk met een eigen PostgreSQL-databank in Docker. De tabel vermeldt per dienst de lokale poort.

| Laag | Lokale poort | PostgreSQL | Gegevens |
| --- | ---: | --- | --- |
| `core_layer` | `7000` | `core-db` | Projecten, leden, waargenomen objecten en experimenten |
| `gps_layer` | `7001` | `gps-db` | GPS-apparaten, ruwe metingen, verwerkte posities en WildFi-gebeurtenissen (`raw.gps`) |
| `sensor_layer` | `7002` | `sensor-db` | Algemene sensoren, metingen en WildFi-gebeurtenissen (`raw.sensor`) |

## Architectuur

GPS en Sensor verwijzen naar waargenomen objecten via de UUID `observed_object_id` die Core beheert. Er zijn geen vreemde sleutels tussen databases. [IoARRHost](../IoARRHost/README.nl.md) publiceert de routes via APISIX.

Stuur WildFi-gebeurtenissen via HTTP naar `/api/ingest/wildfi/...` of lees JSON rechtstreeks uit [IoARRIoT](../IoARRIoT/README.nl.md) met de Django-opdracht `consume_ioarriot_kafka`. Beide routes gebruiken dezelfde idempotente verwerking.

| Kafka | Verwerkingsproces | Django-model |
| --- | --- | --- |
| `raw.gps` | `gps-ioarriot-consumer` | `gps_data.GPSFix` |
| `raw.sensor` | `sensor-ioarriot-consumer` | `sensor_data.DecodedSensorEvent` |

Beide tabellen bewaren de gedecodeerde inhoud, transportmetadata en de volgende velden.

- IoARRIoT — `device_id`, `timestamp`, `source`, `mqtt_topic`, `ingested_at`
- Idempotentie — `event_id`, `payload_hash`

## Vereisten

- Python `>=3.14`
- Docker Engine + Docker Compose (lokale PostgreSQL-database)
- PowerShell

## Lokale installatie

Voer de opdrachten uit vanuit `components/IoARRData`.

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r core_layer\requirements.txt
.\.venv\Scripts\python.exe -m pip install -r gps_layer\requirements.txt
.\.venv\Scripts\python.exe -m pip install -r sensor_layer\requirements.txt
.\.venv\Scripts\python.exe -m pip install pytest pytest-django pytest-cov
```

[`pyproject.toml`](pyproject.toml) vermeldt ook de doelversies. Voor een bewerkbare installatie moet je de drie lagen expliciet als pakketten configureren.

## Lokale controles

Met de afhankelijkheden in `.venv` compileert het script de code, controleert het Django, zoekt het ontbrekende migraties en voert het tests uit. De tweede opdracht controleert alleen GPS.

```powershell
.\scripts\validate.ps1
```

```powershell
.\scripts\validate.ps1 -Layer gps
```

Handmatige controles voor de drie lagen

```powershell
.\.venv\Scripts\python.exe -m compileall -q core_layer gps_layer sensor_layer
cd core_layer; ..\.venv\Scripts\python.exe manage.py check; ..\.venv\Scripts\python.exe -m pytest . --ds=core.settings -q
cd ..\gps_layer; ..\.venv\Scripts\python.exe manage.py check; ..\.venv\Scripts\python.exe -m pytest . --ds=gps.settings -q
cd ..\sensor_layer; ..\.venv\Scripts\python.exe manage.py check; ..\.venv\Scripts\python.exe -m pytest . --ds=sensor.settings -q
cd ..
```

Pas de migraties toe en maak een lokale beheerder voor Core aan. Pas de map en instellingen aan voor `gps_layer` of `sensor_layer`.

```powershell
cd core_layer
..\.venv\Scripts\python.exe manage.py migrate
..\.venv\Scripts\python.exe manage.py createsuperuser
cd ..
```

## Werken met PostgreSQL

Kopieer het voorbeeld als `.env` nog niet bestaat.

```powershell
Copy-Item .env.example .env
```

Vul voor het starten de Django-sleutels, PostgreSQL-wachtwoorden en `IOARRDATA_INGEST_TOKEN` in.

```powershell
docker compose up --build
```

### Status en monitoring

- `GET http://localhost:7000/health/live/`
- `GET http://localhost:7000/health/ready/`
- `GET http://localhost:7000/metrics/`
- `GET http://localhost:7001/health/live/`
- `GET http://localhost:7001/health/ready/`
- `GET http://localhost:7001/metrics/`
- `GET http://localhost:7002/health/live/`
- `GET http://localhost:7002/health/ready/`
- `GET http://localhost:7002/metrics/`

### Beheer van onderzoeksgegevens

- `GET/POST http://localhost:7000/api/experiments/` · `GET/PATCH/DELETE http://localhost:7000/api/experiments/{uuid}/`
  Koppel een experiment aan een Core-project en bestaande waargenomen objecten.
- `GET/POST http://localhost:7002/api/sensors/` · `GET/PATCH/DELETE http://localhost:7002/api/sensors/{uuid}/`
  Metadata van algemene sensoren (`code`, `vendor`, `model`).
- `GET/POST http://localhost:7001/api/gps-sensors/` · `GET/PATCH/DELETE http://localhost:7001/api/gps-sensors/{uuid}/`
  Metadata van GPS-sensoren (`code`, aankoopdatum, frequentie, leverancier, model, simkaart en actieve status).

Deze routes vereisen tijdens ontwikkeling de Django-status staff en in productie de OIDC-beheerdersgroep. Verwijdering van een sensor met gekoppelde metingen, posities of waargenomen objecten geeft `409 Conflict`. Onderzoeksgegevens worden nooit mee verwijderd.

### WildFi

- `GET http://localhost:7001/api/wildfi/gps/`
- `POST http://localhost:7001/api/ingest/wildfi/gps/`
- `POST http://localhost:7001/api/ingest/wildfi/gps/batch/`
- `GET http://localhost:7002/api/wildfi/sensor/`
- `POST http://localhost:7002/api/ingest/wildfi/sensor/`
- `POST http://localhost:7002/api/ingest/wildfi/sensor/batch/`

Stel `IOARRDATA_INGEST_TOKEN` in voor lokale Docker-containers. Stuur dit token in `X-IOARRDATA-INGEST-TOKEN` bij de invoer. Het geeft geen lees- of beheerrechten.

Voor beheer en WildFi-lijsten kan lokaal personeel een DRF-sessie of Basic gebruiken. OIDC-introspectie controleert de status van het bearertoken, uitgever, doelgroep, stabiel subject en beheerdersgroep zonder een gebruiker op te slaan. Lever de clientgegevens via een geheimenbeheerder.

- `IOARRDATA_OIDC_INTROSPECTION_URL`, `IOARRDATA_OIDC_ISSUER`, `IOARRDATA_OIDC_AUDIENCE`
- `IOARRDATA_OIDC_CLIENT_ID`, `IOARRDATA_OIDC_CLIENT_SECRET`
- `IOARRDATA_OIDC_GROUPS_CLAIM`, `IOARRDATA_OIDC_READ_GROUPS`, `IOARRDATA_OIDC_ADMIN_GROUPS`, `IOARRDATA_OIDC_TIMEOUT_SECONDS`

De lees- en beheerdersgroepen moeten verschillend en gevuld zijn. Alleen leesrechten volstaan niet voor wetenschappelijke eindpunten. Ontbrekende of tegenstrijdige OIDC-instellingen blokkeren aanvragen met een bearertoken.

### Kafka

Start beide consumers met het IoARRIoT-profiel.

```powershell
docker compose --profile ioarriot up --build
```

- `IOARRDATA_KAFKA_BOOTSTRAP_SERVERS` — standaardwaarde `kafka1:9092,kafka2:9092,kafka3:9092`.
- `IOARRDATA_KAFKA_SECURITY_PROTOCOL=SASL_SSL` — Stel voor beveiligde clusters de SASL-gegevens en certificaatpaden in volgens [`.env.example`](.env.example). Terugvalwaarden — IoARRIoT `KAFKA_*`.

In Kubernetes gebruikt elke worker intern poort `9100`.

- `/healthz` — alleen de processtatus.
- `/readyz` — recente geslaagde Kafka-aanvraag en bereikbare database.
- `/metrics` — resultaten, fouten bij ophalen, commit en databasetoegang, histogrammen van schrijftijd en leeftijd bij eerste opslag. Enige labels — `service`, `result`.
- Instellingen — `IOARRDATA_CONSUMER_METRICS_PORT`, `IOARRDATA_CONSUMER_STALE_AFTER_SECONDS`, `IOARRDATA_CONSUMER_DATABASE_CHECK_INTERVAL_SECONDS`.

Een replica zonder partitie kan tijdens een geleidelijke update gereed blijven. De capaciteitsmelding gebruikt `ioarrdata_consumer_kafka_assigned` om te signaleren dat geen enkele replica een partitie heeft.

## Afspraken voor gegevensinvoer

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

Batcheindpunten accepteren een JSON-array of `{"events": [...]}`.

| IoARRIoT | Opgeslagen velden |
| --- | --- |
| `altitude_m`, `speed_m_s`, `heading_deg` | `altitude`, `speed`, `heading` |
| Toegestane aliassen | `alt`, `course`, `lat`, `lon`, `lng` |

Voor `raw.sensor` bepaalt IoARRData `sensor_type` in deze volgorde.

1. `sensor_type` (hoogste niveau)
2. `payload.sensor_type`
3. `payload.type`
4. Bekend achtervoegsel van `mqtt_topic` (`imu`, `environment`, `proximity`, `movement`, `metadata`, …)
5. Afleiding uit de sleutels van het bericht

| HTTP | Betekenis |
| --- | --- |
| `201 Created` | Gebeurtenis opgeslagen |
| `200 OK` | Bekende gebeurtenis of verwerkte batch |
| `400 Bad Request` | Ongeldige inhoud. `detail` vermeldt waar mogelijk het veld. |
| `403 Forbidden` | Ongeldig invoertoken |

De combinatie `source` + `event_id` voorkomt dubbele invoer. Zonder gebeurtenis-ID berekent de dienst een stabiele `payload_hash` op basis van de inhoud.

De productiecontrole vereist voor elk topic `min.insync.replicas >= 2` en `unclean.leader.election.enable=false`. Geef het Kafka-account van de job alleen toegang tot metadata en `Describe`, `DescribeConfigs`. Verleen geen rechten om berichten te schrijven of topics te wijzigen.

## Gebeurtenissen lezen

Personeel kan filteren op apparaat en tijdvak. [IoARRInterface](../IoARRInterface/README.nl.md) vraagt de 20 recentste resultaten op met `summary=true`.

```powershell
Invoke-RestMethod "http://localhost:7001/api/wildfi/gps/?device_id=wildfi-17&from=2026-05-24T12:00:00Z&to=2026-05-24T13:00:00Z&limit=20&summary=true"
Invoke-RestMethod "http://localhost:7002/api/wildfi/sensor/?device_id=wildfi-17&sensor_type=temperature&from=2026-05-24T12:00:00Z&to=2026-05-24T13:00:00Z&limit=20&summary=true"
```

- GPS — `id`, `device_id`, `observed_object_id`, `timestamp`, `latitude`, `longitude`
- Sensor — `id`, `device_id`, `observed_object_id`, `timestamp`, `sensor_type`

De server laat `payload`, transportmetadata en andere details weg uit de samenvatting. Laat `summary=true` weg voor de volledige gegevens met dezelfde rechten.

## Beheergrenzen

De API’s beheren experimentkoppelingen en sensormetadata. Kaarten, bulkimport of -verzameling, routering en bewaartermijnen zijn niet beschikbaar. Toegangslijsten in IoARRInterface regelen alleen de zichtbaarheid in de IoARRHost-catalogus. Ze bieden geen IoARRData-opslag of rechten per rij voor GPS- en Sensor-gebeurtenissen.

## Beveiligd Compose-profiel

Gebruik dit profiel lokaal of voor staging. Implementeer de volledige productieomgeving vanuit `deploy/kubernetes/` in de [hoofdmap van IoARR](../../docs/deployment.md). Geef de variabelen uit `.env.example` voor Kafka-tests vóór het starten via de geheimenbeheerder door aan Compose.

```powershell
docker compose -f docker-compose.yml -f docker-compose.prod.yml --profile ioarriot up --build
```

### Verplichte variabelen

- `CORE_DJANGO_SECRET_KEY`, `GPS_DJANGO_SECRET_KEY`, `SENSOR_DJANGO_SECRET_KEY`
- `CORE_DJANGO_ALLOWED_HOSTS`, `GPS_DJANGO_ALLOWED_HOSTS`, `SENSOR_DJANGO_ALLOWED_HOSTS`
- `CORE_DATABASE_HOST`, `GPS_DATABASE_HOST`, `SENSOR_DATABASE_HOST`
- `CORE_DATABASE_USER`, `GPS_DATABASE_USER`, `SENSOR_DATABASE_USER`
- `CORE_DATABASE_PASSWORD`, `GPS_DATABASE_PASSWORD`, `SENSOR_DATABASE_PASSWORD`
- `DATABASE_SSLMODE=verify-full`, `DATABASE_SSLROOTCERT_SOURCE` (pad naar het PostgreSQL-CA-certificaat)
- `IOARRDATA_INGEST_TOKEN` (GPS, Sensor)
- `IOARRDATA_KAFKA_BOOTSTRAP_SERVERS`, `IOARRDATA_KAFKA_SASL_USERNAME`, `IOARRDATA_KAFKA_SASL_PASSWORD`, `IOARRDATA_KAFKA_SSL_CAFILE_SOURCE`

De containers voeren vóór migraties `python manage.py check --deploy` uit. Ze vereisen HTTPS, HSTS, controle van het PostgreSQL-certificaat en de hostnaam en een invoertoken voor GPS en Sensor. `docker-compose.prod.yml` koppelt beide CA-certificaten alleen-lezen onder `/run/secrets` en vereist `SASL_SSL`, controle van de Kafka-hostnaam en ingevulde SASL-gegevens. Bewaar productiewachtwoorden nooit in `.env` of Git.

### Optionele variabelen en standaardwaarden

- `CORE_DATABASE_NAME`, `GPS_DATABASE_NAME`, `SENSOR_DATABASE_NAME`
- `IOARRDATA_KAFKA_AUTO_OFFSET_RESET`, `IOARRDATA_KAFKA_MAX_RECORDS`, `IOARRDATA_KAFKA_POLL_TIMEOUT_MS`
- `IOARRDATA_KAFKA_SASL_MECHANISM` → `SCRAM-SHA-512`
- `IOARRDATA_KAFKA_SSL_CERTFILE`, `IOARRDATA_KAFKA_SSL_KEYFILE` (optionele TLS-clientidentiteit buiten het standaardprofiel)
- `IOARRDATA_GPS_KAFKA_TOPIC`, `IOARRDATA_GPS_KAFKA_GROUP_ID`, `IOARRDATA_SENSOR_KAFKA_TOPIC`, `IOARRDATA_SENSOR_KAFKA_GROUP_ID`
- `SENTRY_DSN`, `SENTRY_ENVIRONMENT`, `SENTRY_TRACES_SAMPLE_RATE`, `SENTRY_SEND_DEFAULT_PII`
- `DJANGO_SECURE_SSL_REDIRECT`, `DJANGO_SECURE_HSTS_INCLUDE_SUBDOMAINS`, `DJANGO_SECURE_HSTS_PRELOAD` → `true`
- `DJANGO_SECURE_HSTS_SECONDS` → `31536000`

In productie geldt `DJANGO_DEBUG=false`. Ongeldige waarden verhinderen het opstarten.

- `DATABASE_CONN_MAX_AGE`, `DJANGO_SECURE_HSTS_SECONDS` — niet-negatieve gehele getallen.
- `SENTRY_TRACES_SAMPLE_RATE` — `0` ≤ waarde ≤ `1`.

## Beheer

- `/metrics/` — meetwaarden voor Prometheus.
- Voer migraties per laag uit voordat je verkeer toelaat.
- Gebruik lokaal het lege sjabloon `.env.example`. Geef productiegeheimen door zonder permanente bestanden.
- `docker-compose.dev.yml`, `docker-compose.staging.yml` — leeg, geen aangepaste instellingen.
