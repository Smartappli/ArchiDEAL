# IoARRData

**English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Nederlands](README.nl.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![GitHub Pages](https://img.shields.io/badge/docs-IoARR-006451)](https://smartappli.github.io/IoARR/)

[IoARR](../../README.md) · [Handbook](https://smartappli.github.io/IoARR/en/) · [Interactive labs](https://smartappli.github.io/IoARR/lab.html#en/30-replay)

Where should you look for a missing reading? Start with the type of data. IoARRData runs three independent Django services, each with its own PostgreSQL database in Docker. The table gives you the local port for each one.

| Layer | Local port | PostgreSQL | Data |
| --- | ---: | --- | --- |
| `core_layer` | `7000` | `core-db` | Projects, members, observed objects and experiments |
| `gps_layer` | `7001` | `gps-db` | GPS devices, raw fixes, processed positions and WildFi events (`raw.gps`) |
| `sensor_layer` | `7002` | `sensor-db` | Generic sensors, measurements and WildFi events (`raw.sensor`) |

## Architecture

GPS and Sensor reference observed objects by the UUID `observed_object_id` managed by Core. There are no cross-database foreign keys. [IoARRHost](../IoARRHost/README.md) publishes the routes through APISIX.

Send WildFi events by HTTP to `/api/ingest/wildfi/...` or consume JSON directly from [IoARRIoT](../IoARRIoT/README.md) with the Django command `consume_ioarriot_kafka`. Both paths use the same idempotent ingestion logic.

| Kafka | Worker | Django model |
| --- | --- | --- |
| `raw.gps` | `gps-ioarriot-consumer` | `gps_data.GPSFix` |
| `raw.sensor` | `sensor-ioarriot-consumer` | `sensor_data.DecodedSensorEvent` |

Both tables store the decoded payload, transport metadata and these fields.

- IoARRIoT — `device_id`, `timestamp`, `source`, `mqtt_topic`, `ingested_at`
- Idempotency — `event_id`, `payload_hash`

## Prerequisites

- Python `>=3.14`
- Docker Engine + Docker Compose (local PostgreSQL)
- PowerShell

## Local installation

Run the commands from `components/IoARRData`.

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r core_layer\requirements.txt
.\.venv\Scripts\python.exe -m pip install -r gps_layer\requirements.txt
.\.venv\Scripts\python.exe -m pip install -r sensor_layer\requirements.txt
.\.venv\Scripts\python.exe -m pip install pytest pytest-django pytest-cov
```

[`pyproject.toml`](pyproject.toml) also lists the target versions. Editable installation requires explicit packaging of the three layers.

## Local checks

With dependencies in `.venv`, run the script to compile the code, check Django, detect missing migrations and run tests. Use the second command to limit the checks to GPS.

```powershell
.\scripts\validate.ps1
```

```powershell
.\scripts\validate.ps1 -Layer gps
```

Manual checks for all three layers

```powershell
.\.venv\Scripts\python.exe -m compileall -q core_layer gps_layer sensor_layer
cd core_layer; ..\.venv\Scripts\python.exe manage.py check; ..\.venv\Scripts\python.exe -m pytest . --ds=core.settings -q
cd ..\gps_layer; ..\.venv\Scripts\python.exe manage.py check; ..\.venv\Scripts\python.exe -m pytest . --ds=gps.settings -q
cd ..\sensor_layer; ..\.venv\Scripts\python.exe manage.py check; ..\.venv\Scripts\python.exe -m pytest . --ds=sensor.settings -q
cd ..
```

Apply migrations and create a local administrator for Core. Adjust the directory and settings for `gps_layer` or `sensor_layer`.

```powershell
cd core_layer
..\.venv\Scripts\python.exe manage.py migrate
..\.venv\Scripts\python.exe manage.py createsuperuser
cd ..
```

## Run with PostgreSQL

If `.env` does not exist, copy the template.

```powershell
Copy-Item .env.example .env
```

Fill in the Django keys, PostgreSQL passwords and `IOARRDATA_INGEST_TOKEN` before starting the services.

```powershell
docker compose up --build
```

### Health and observability

- `GET http://localhost:7000/health/live/`
- `GET http://localhost:7000/health/ready/`
- `GET http://localhost:7000/metrics/`
- `GET http://localhost:7001/health/live/`
- `GET http://localhost:7001/health/ready/`
- `GET http://localhost:7001/metrics/`
- `GET http://localhost:7002/health/live/`
- `GET http://localhost:7002/health/ready/`
- `GET http://localhost:7002/metrics/`

### Research administration

- `GET/POST http://localhost:7000/api/experiments/` · `GET/PATCH/DELETE http://localhost:7000/api/experiments/{uuid}/`
  Link an experiment to a Core project and existing observed objects.
- `GET/POST http://localhost:7002/api/sensors/` · `GET/PATCH/DELETE http://localhost:7002/api/sensors/{uuid}/`
  Generic sensor metadata (`code`, `vendor`, `model`).
- `GET/POST http://localhost:7001/api/gps-sensors/` · `GET/PATCH/DELETE http://localhost:7001/api/gps-sensors/{uuid}/`
  GPS sensor metadata (`code`, purchase date, frequency, vendor, model, SIM card and active status).

These routes require Django staff access in development or OIDC administrator group membership in production. Deleting a sensor with linked measurements, positions or observed objects returns `409 Conflict`. Deleting metadata cannot trigger a cascading deletion of scientific data.

### WildFi

- `GET http://localhost:7001/api/wildfi/gps/`
- `POST http://localhost:7001/api/ingest/wildfi/gps/`
- `POST http://localhost:7001/api/ingest/wildfi/gps/batch/`
- `GET http://localhost:7002/api/wildfi/sensor/`
- `POST http://localhost:7002/api/ingest/wildfi/sensor/`
- `POST http://localhost:7002/api/ingest/wildfi/sensor/batch/`

Set `IOARRDATA_INGEST_TOKEN` for local Docker. When configured, send it in `X-IOARRDATA-INGEST-TOKEN` to ingest events. It grants no read or administrative access.

Administration and WildFi lists accept DRF session or Basic authentication for local staff. OIDC introspection checks an active bearer token, issuer, audience, stable subject and administrator group without creating a persistent user. Supply client credentials through a secret manager.

- `IOARRDATA_OIDC_INTROSPECTION_URL`, `IOARRDATA_OIDC_ISSUER`, `IOARRDATA_OIDC_AUDIENCE`
- `IOARRDATA_OIDC_CLIENT_ID`, `IOARRDATA_OIDC_CLIENT_SECRET`
- `IOARRDATA_OIDC_GROUPS_CLAIM`, `IOARRDATA_OIDC_READ_GROUPS`, `IOARRDATA_OIDC_ADMIN_GROUPS`, `IOARRDATA_OIDC_TIMEOUT_SECONDS`

Read and admin groups must be distinct and nonempty. Read membership alone cannot access scientific endpoints. Missing or inconsistent OIDC settings block bearer requests.

### Kafka

Start both consumers with the IoARRIoT profile.

```powershell
docker compose --profile ioarriot up --build
```

- `IOARRDATA_KAFKA_BOOTSTRAP_SERVERS` — default `kafka1:9092,kafka2:9092,kafka3:9092`.
- `IOARRDATA_KAFKA_SECURITY_PROTOCOL=SASL_SSL` — For secure clusters set SASL credentials and certificate paths as in [`.env.example`](.env.example). Fallback values come from — IoARRIoT `KAFKA_*`.

On Kubernetes each worker exposes internal port `9100`.

- `/healthz` — process only.
- `/readyz` — recent successful Kafka poll and reachable database.
- `/metrics` — outcomes, poll, commit and database errors, histograms of write duration and event age at first storage. Labels only — `service`, `result`.
- Settings — `IOARRDATA_CONSUMER_METRICS_PORT`, `IOARRDATA_CONSUMER_STALE_AFTER_SECONDS`, `IOARRDATA_CONSUMER_DATABASE_CHECK_INTERVAL_SECONDS`.

An idle replica with no partition can remain ready during a rolling update. The capacity alert uses `ioarrdata_consumer_kafka_assigned` to detect when no replica has a partition.

## Ingestion contracts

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

Batch endpoints accept a JSON array or `{"events": [...]}`.

| IoARRIoT | Stored fields |
| --- | --- |
| `altitude_m`, `speed_m_s`, `heading_deg` | `altitude`, `speed`, `heading` |
| Accepted aliases | `alt`, `course`, `lat`, `lon`, `lng` |

IoARRData determines `sensor_type` for `raw.sensor` in this order.

1. `sensor_type` (top level)
2. `payload.sensor_type`
3. `payload.type`
4. Known suffix of `mqtt_topic` (`imu`, `environment`, `proximity`, `movement`, `metadata`, …)
5. Inference from payload keys

| HTTP | Meaning |
| --- | --- |
| `201 Created` | Event inserted |
| `200 OK` | Known event or processed batch |
| `400 Bad Request` | Invalid payload. `detail` identifies the field when possible. |
| `403 Forbidden` | Invalid ingestion token |

The pair `source` + `event_id` prevents duplicate inserts. Without an event ID, the service computes a stable `payload_hash` from the event content.

Production preflight checks every runtime topic for `min.insync.replicas >= 2` and `unclean.leader.election.enable=false`. Allow the Kafka job account to read metadata and use `Describe`, `DescribeConfigs`. Do not grant write or topic modification rights.

## Read events

Staff can filter by device and time interval. [IoARRInterface](../IoARRInterface/README.md) requests the 20 most recent results with `summary=true`.

```powershell
Invoke-RestMethod "http://localhost:7001/api/wildfi/gps/?device_id=wildfi-17&from=2026-05-24T12:00:00Z&to=2026-05-24T13:00:00Z&limit=20&summary=true"
Invoke-RestMethod "http://localhost:7002/api/wildfi/sensor/?device_id=wildfi-17&sensor_type=temperature&from=2026-05-24T12:00:00Z&to=2026-05-24T13:00:00Z&limit=20&summary=true"
```

- GPS — `id`, `device_id`, `observed_object_id`, `timestamp`, `latitude`, `longitude`
- Sensor — `id`, `device_id`, `observed_object_id`, `timestamp`, `sensor_type`

The summary response excludes `payload`, transport metadata and all other details at the server. Omit `summary=true` to request the full record with the same permissions.

## Management limits

The APIs manage experiment links and sensor metadata. Maps, bulk import or acquisition, routing and retention settings are unavailable. Dataset access lists in IoARRInterface only control IoARRHost catalog visibility. They provide no IoARRData storage or row-level permissions for GPS and Sensor events.

## Hardened Compose profile

Use this profile for local or staging checks. Deploy the complete production system from `deploy/kubernetes/` at the [IoARR root](../../docs/deployment.md). For Kafka checks export the variables in `.env.example` from the secret manager to the Compose process before starting it.

```powershell
docker compose -f docker-compose.yml -f docker-compose.prod.yml --profile ioarriot up --build
```

### Required variables

- `CORE_DJANGO_SECRET_KEY`, `GPS_DJANGO_SECRET_KEY`, `SENSOR_DJANGO_SECRET_KEY`
- `CORE_DJANGO_ALLOWED_HOSTS`, `GPS_DJANGO_ALLOWED_HOSTS`, `SENSOR_DJANGO_ALLOWED_HOSTS`
- `CORE_DATABASE_HOST`, `GPS_DATABASE_HOST`, `SENSOR_DATABASE_HOST`
- `CORE_DATABASE_USER`, `GPS_DATABASE_USER`, `SENSOR_DATABASE_USER`
- `CORE_DATABASE_PASSWORD`, `GPS_DATABASE_PASSWORD`, `SENSOR_DATABASE_PASSWORD`
- `DATABASE_SSLMODE=verify-full`, `DATABASE_SSLROOTCERT_SOURCE` (PostgreSQL CA path)
- `IOARRDATA_INGEST_TOKEN` (GPS, Sensor)
- `IOARRDATA_KAFKA_BOOTSTRAP_SERVERS`, `IOARRDATA_KAFKA_SASL_USERNAME`, `IOARRDATA_KAFKA_SASL_PASSWORD`, `IOARRDATA_KAFKA_SSL_CAFILE_SOURCE`

Containers run `python manage.py check --deploy` before migrations. They require HTTPS, HSTS, PostgreSQL certificate and hostname verification, plus ingestion tokens for GPS and Sensor. `docker-compose.prod.yml` mounts both CA certificates read-only under `/run/secrets` and enforces `SASL_SSL`, Kafka hostname verification and nonempty SASL credentials. Never write production passwords to `.env` or Git.

### Optional variables and defaults

- `CORE_DATABASE_NAME`, `GPS_DATABASE_NAME`, `SENSOR_DATABASE_NAME`
- `IOARRDATA_KAFKA_AUTO_OFFSET_RESET`, `IOARRDATA_KAFKA_MAX_RECORDS`, `IOARRDATA_KAFKA_POLL_TIMEOUT_MS`
- `IOARRDATA_KAFKA_SASL_MECHANISM` → `SCRAM-SHA-512`
- `IOARRDATA_KAFKA_SSL_CERTFILE`, `IOARRDATA_KAFKA_SSL_KEYFILE` (optional client TLS outside standard Compose)
- `IOARRDATA_GPS_KAFKA_TOPIC`, `IOARRDATA_GPS_KAFKA_GROUP_ID`, `IOARRDATA_SENSOR_KAFKA_TOPIC`, `IOARRDATA_SENSOR_KAFKA_GROUP_ID`
- `SENTRY_DSN`, `SENTRY_ENVIRONMENT`, `SENTRY_TRACES_SAMPLE_RATE`, `SENTRY_SEND_DEFAULT_PII`
- `DJANGO_SECURE_SSL_REDIRECT`, `DJANGO_SECURE_HSTS_INCLUDE_SUBDOMAINS`, `DJANGO_SECURE_HSTS_PRELOAD` → `true`
- `DJANGO_SECURE_HSTS_SECONDS` → `31536000`

Production enforces `DJANGO_DEBUG=false`. Startup rejects invalid values.

- `DATABASE_CONN_MAX_AGE`, `DJANGO_SECURE_HSTS_SECONDS` — nonnegative integers.
- `SENTRY_TRACES_SAMPLE_RATE` — `0` ≤ rate ≤ `1`.

## Operations

- `/metrics/` — Prometheus-compatible metrics.
- Apply migrations per layer before admitting traffic.
- Use the blank `.env.example` locally. Inject production secrets without persistent files.
- `docker-compose.dev.yml`, `docker-compose.staging.yml` — empty, no overrides.
