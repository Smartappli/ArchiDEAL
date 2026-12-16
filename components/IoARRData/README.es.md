# IoARRData

[English](README.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Nederlands](README.nl.md) · **Español** · [Português](README.pt.md)

[![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![GitHub Pages](https://img.shields.io/badge/docs-IoARR-006451)](https://smartappli.github.io/IoARR/)

[IoARR](../../README.es.md) · [Manual](https://smartappli.github.io/IoARR/es/) · [Prácticas interactivas](https://smartappli.github.io/IoARR/lab.html#es/30-replay)

¿Dónde buscarías una medición que falta? El tipo de dato te indica qué servicio consultar. IoARRData reúne tres servicios Django independientes, cada uno con su propia base de datos PostgreSQL en Docker. La tabla indica el puerto local de cada servicio.

| Capa | Puerto local | PostgreSQL | Datos |
| --- | ---: | --- | --- |
| `core_layer` | `7000` | `core-db` | Proyectos, miembros, objetos observados y experimentos |
| `gps_layer` | `7001` | `gps-db` | Sensores GPS, lecturas brutas, posiciones procesadas y eventos WildFi (`raw.gps`) |
| `sensor_layer` | `7002` | `sensor-db` | Sensores genéricos, mediciones y eventos WildFi (`raw.sensor`) |

## Arquitectura

GPS y Sensor identifican los objetos observados mediante el UUID `observed_object_id` gestionado por Core, sin claves foráneas entre bases. [IoARRHost](../IoARRHost/README.es.md) publica las rutas mediante APISIX.

Envía eventos WildFi por HTTP a `/api/ingest/wildfi/...` o consume el JSON de [IoARRIoT](../IoARRIoT/README.es.md) directamente con el comando Django `consume_ioarriot_kafka`. Ambas vías utilizan la misma lógica de ingesta idempotente.

| Kafka | Proceso | Modelo Django |
| --- | --- | --- |
| `raw.gps` | `gps-ioarriot-consumer` | `gps_data.GPSFix` |
| `raw.sensor` | `sensor-ioarriot-consumer` | `sensor_data.DecodedSensorEvent` |

Ambas tablas guardan el contenido decodificado, los metadatos de transporte y los campos siguientes.

- IoARRIoT — `device_id`, `timestamp`, `source`, `mqtt_topic`, `ingested_at`
- Idempotencia — `event_id`, `payload_hash`

## Requisitos

- Python `>=3.14`
- Docker Engine + Docker Compose (PostgreSQL local)
- PowerShell

## Instalación local

Ejecuta los comandos desde `components/IoARRData`.

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r core_layer\requirements.txt
.\.venv\Scripts\python.exe -m pip install -r gps_layer\requirements.txt
.\.venv\Scripts\python.exe -m pip install -r sensor_layer\requirements.txt
.\.venv\Scripts\python.exe -m pip install pytest pytest-django pytest-cov
```

[`pyproject.toml`](pyproject.toml) también recoge las versiones previstas. La instalación en modo editable exige configurar explícitamente el empaquetado de las tres capas.

## Verificaciones locales

Con las dependencias en `.venv`, el script compila el código, comprueba Django, detecta migraciones pendientes y ejecuta las pruebas. El segundo comando limita la verificación a GPS.

```powershell
.\scripts\validate.ps1
```

```powershell
.\scripts\validate.ps1 -Layer gps
```

Comprobaciones manuales de las tres capas

```powershell
.\.venv\Scripts\python.exe -m compileall -q core_layer gps_layer sensor_layer
cd core_layer; ..\.venv\Scripts\python.exe manage.py check; ..\.venv\Scripts\python.exe -m pytest . --ds=core.settings -q
cd ..\gps_layer; ..\.venv\Scripts\python.exe manage.py check; ..\.venv\Scripts\python.exe -m pytest . --ds=gps.settings -q
cd ..\sensor_layer; ..\.venv\Scripts\python.exe manage.py check; ..\.venv\Scripts\python.exe -m pytest . --ds=sensor.settings -q
cd ..
```

Aplica las migraciones y crea un administrador local de Core. Adapta el directorio y los ajustes para `gps_layer` o `sensor_layer`.

```powershell
cd core_layer
..\.venv\Scripts\python.exe manage.py migrate
..\.venv\Scripts\python.exe manage.py createsuperuser
cd ..
```

## Ejecución con PostgreSQL

Si `.env` no existe, copia la plantilla.

```powershell
Copy-Item .env.example .env
```

Configura las claves de Django, las contraseñas de PostgreSQL e `IOARRDATA_INGEST_TOKEN` antes del arranque.

```powershell
docker compose up --build
```

### Estado y supervisión

- `GET http://localhost:7000/health/live/`
- `GET http://localhost:7000/health/ready/`
- `GET http://localhost:7000/metrics/`
- `GET http://localhost:7001/health/live/`
- `GET http://localhost:7001/health/ready/`
- `GET http://localhost:7001/metrics/`
- `GET http://localhost:7002/health/live/`
- `GET http://localhost:7002/health/ready/`
- `GET http://localhost:7002/metrics/`

### Gestión de datos científicos

- `GET/POST http://localhost:7000/api/experiments/` · `GET/PATCH/DELETE http://localhost:7000/api/experiments/{uuid}/`
  Vincula un experimento con un proyecto de Core y objetos observados existentes.
- `GET/POST http://localhost:7002/api/sensors/` · `GET/PATCH/DELETE http://localhost:7002/api/sensors/{uuid}/`
  Metadatos de sensores genéricos (`code`, `vendor`, `model`).
- `GET/POST http://localhost:7001/api/gps-sensors/` · `GET/PATCH/DELETE http://localhost:7001/api/gps-sensors/{uuid}/`
  Metadatos de sensores GPS (`code`, fecha de compra, frecuencia, proveedor, modelo, tarjeta SIM y estado activo).

Estas rutas requieren personal autorizado de Django en desarrollo o el grupo de administración OIDC en producción. Eliminar un sensor con mediciones, posiciones u objetos observados vinculados devuelve `409 Conflict`. Los datos científicos nunca se eliminan en cascada.

### WildFi

- `GET http://localhost:7001/api/wildfi/gps/`
- `POST http://localhost:7001/api/ingest/wildfi/gps/`
- `POST http://localhost:7001/api/ingest/wildfi/gps/batch/`
- `GET http://localhost:7002/api/wildfi/sensor/`
- `POST http://localhost:7002/api/ingest/wildfi/sensor/`
- `POST http://localhost:7002/api/ingest/wildfi/sensor/batch/`

Define `IOARRDATA_INGEST_TOKEN` para Docker local y envíalo en la cabecera `X-IOARRDATA-INGEST-TOKEN` durante la ingesta. No concede acceso de lectura ni de administración.

La administración y las listas WildFi admiten una sesión DRF o autenticación Basic para el personal local. La introspección OIDC verifica la actividad del token Bearer, el emisor, la audiencia, el sujeto estable y el grupo administrador sin crear un usuario persistente. Proporciona las credenciales de cliente mediante un gestor de secretos.

- `IOARRDATA_OIDC_INTROSPECTION_URL`, `IOARRDATA_OIDC_ISSUER`, `IOARRDATA_OIDC_AUDIENCE`
- `IOARRDATA_OIDC_CLIENT_ID`, `IOARRDATA_OIDC_CLIENT_SECRET`
- `IOARRDATA_OIDC_GROUPS_CLAIM`, `IOARRDATA_OIDC_READ_GROUPS`, `IOARRDATA_OIDC_ADMIN_GROUPS`, `IOARRDATA_OIDC_TIMEOUT_SECONDS`

Los grupos de lectura y administración deben ser distintos y no estar vacíos. El permiso de lectura no basta para las rutas científicas. Una configuración OIDC ausente o incoherente bloquea las peticiones Bearer.

### Kafka

Inicia los dos consumidores con el perfil de IoARRIoT.

```powershell
docker compose --profile ioarriot up --build
```

- `IOARRDATA_KAFKA_BOOTSTRAP_SERVERS` — valor predeterminado `kafka1:9092,kafka2:9092,kafka3:9092`.
- `IOARRDATA_KAFKA_SECURITY_PROTOCOL=SASL_SSL` — Para clústeres seguros, configura las credenciales SASL y las rutas de los certificados según [`.env.example`](.env.example). Valores alternativos — IoARRIoT `KAFKA_*`.

En Kubernetes, cada proceso expone el puerto interno `9100`.

- `/healthz` — solo el proceso.
- `/readyz` — consulta reciente de Kafka correcta y base accesible.
- `/metrics` — resultados, errores de consulta, confirmación y base de datos, histogramas de duración de escritura y antigüedad en la primera inserción. Únicas etiquetas — `service`, `result`.
- Ajustes — `IOARRDATA_CONSUMER_METRICS_PORT`, `IOARRDATA_CONSUMER_STALE_AFTER_SECONDS`, `IOARRDATA_CONSUMER_DATABASE_CHECK_INTERVAL_SECONDS`.

Una réplica sin partición puede seguir disponible durante una actualización progresiva. La alerta de capacidad usa `ioarrdata_consumer_kafka_assigned` para detectar si ninguna réplica tiene una partición.

## Contratos de ingesta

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

Las rutas por lotes aceptan una matriz JSON o `{"events": [...]}`.

| IoARRIoT | Campos almacenados |
| --- | --- |
| `altitude_m`, `speed_m_s`, `heading_deg` | `altitude`, `speed`, `heading` |
| Alias aceptados | `alt`, `course`, `lat`, `lon`, `lng` |

En `raw.sensor`, IoARRData determina `sensor_type` por este orden.

1. `sensor_type` (nivel superior)
2. `payload.sensor_type`
3. `payload.type`
4. Sufijo conocido de `mqtt_topic` (`imu`, `environment`, `proximity`, `movement`, `metadata`, …)
5. Deducción a partir de las claves del contenido

| HTTP | Significado |
| --- | --- |
| `201 Created` | Evento insertado |
| `200 OK` | Evento conocido o lote procesado |
| `400 Bad Request` | Contenido no válido. `detail` indica el campo si se conoce. |
| `403 Forbidden` | Token de ingesta no válido |

El par `source` + `event_id` evita duplicados. Si falta el identificador, el servicio calcula un `payload_hash` estable a partir del contenido.

La comprobación previa de producción exige para cada tema `min.insync.replicas >= 2` y `unclean.leader.election.enable=false`. Limita la cuenta Kafka del trabajo a la lectura de metadatos y a `Describe`, `DescribeConfigs`. No concedas permisos para publicar o modificar temas.

## Lectura de eventos

El personal puede filtrar por dispositivo e intervalo de tiempo. [IoARRInterface](../IoARRInterface/README.es.md) solicita los últimos 20 resultados con `summary=true`.

```powershell
Invoke-RestMethod "http://localhost:7001/api/wildfi/gps/?device_id=wildfi-17&from=2026-05-24T12:00:00Z&to=2026-05-24T13:00:00Z&limit=20&summary=true"
Invoke-RestMethod "http://localhost:7002/api/wildfi/sensor/?device_id=wildfi-17&sensor_type=temperature&from=2026-05-24T12:00:00Z&to=2026-05-24T13:00:00Z&limit=20&summary=true"
```

- GPS — `id`, `device_id`, `observed_object_id`, `timestamp`, `latitude`, `longitude`
- Sensor — `id`, `device_id`, `observed_object_id`, `timestamp`, `sensor_type`

El servidor excluye del resumen el campo `payload`, los metadatos de transporte y demás detalles. Omite `summary=true` para obtener el registro completo con los mismos permisos.

## Límites de gestión

Las API gestionan asociaciones de experimentos y metadatos de sensores. No ofrecen mapas, importación o captura masivas ni ajustes de enrutamiento o retención. Las listas de acceso de IoARRInterface solo controlan la visibilidad del catálogo de IoARRHost. No proporcionan almacenamiento en IoARRData ni permisos por fila para eventos GPS y Sensor.

## Perfil de Compose reforzado

Usa este perfil en local o en preproducción. Despliega la producción completa desde `deploy/kubernetes/` en la [raíz de IoARR](../../docs/deployment.md). Para probar Kafka, inyecta las variables de `.env.example` desde el gestor de secretos en el proceso de Compose antes de iniciarlo.

```powershell
docker compose -f docker-compose.yml -f docker-compose.prod.yml --profile ioarriot up --build
```

### Variables obligatorias

- `CORE_DJANGO_SECRET_KEY`, `GPS_DJANGO_SECRET_KEY`, `SENSOR_DJANGO_SECRET_KEY`
- `CORE_DJANGO_ALLOWED_HOSTS`, `GPS_DJANGO_ALLOWED_HOSTS`, `SENSOR_DJANGO_ALLOWED_HOSTS`
- `CORE_DATABASE_HOST`, `GPS_DATABASE_HOST`, `SENSOR_DATABASE_HOST`
- `CORE_DATABASE_USER`, `GPS_DATABASE_USER`, `SENSOR_DATABASE_USER`
- `CORE_DATABASE_PASSWORD`, `GPS_DATABASE_PASSWORD`, `SENSOR_DATABASE_PASSWORD`
- `DATABASE_SSLMODE=verify-full`, `DATABASE_SSLROOTCERT_SOURCE` (ruta de la CA de PostgreSQL)
- `IOARRDATA_INGEST_TOKEN` (GPS, Sensor)
- `IOARRDATA_KAFKA_BOOTSTRAP_SERVERS`, `IOARRDATA_KAFKA_SASL_USERNAME`, `IOARRDATA_KAFKA_SASL_PASSWORD`, `IOARRDATA_KAFKA_SSL_CAFILE_SOURCE`

Los contenedores ejecutan `python manage.py check --deploy` antes de las migraciones. Exigen HTTPS, HSTS, verificación del certificado y del nombre del servidor PostgreSQL y un token de ingesta para GPS y Sensor. `docker-compose.prod.yml` monta ambos certificados de CA en modo de solo lectura en `/run/secrets` y exige `SASL_SSL`, verificar el nombre del servidor Kafka y credenciales SASL no vacías. Nunca guardes contraseñas de producción en `.env` ni en Git.

### Variables opcionales y valores predeterminados

- `CORE_DATABASE_NAME`, `GPS_DATABASE_NAME`, `SENSOR_DATABASE_NAME`
- `IOARRDATA_KAFKA_AUTO_OFFSET_RESET`, `IOARRDATA_KAFKA_MAX_RECORDS`, `IOARRDATA_KAFKA_POLL_TIMEOUT_MS`
- `IOARRDATA_KAFKA_SASL_MECHANISM` → `SCRAM-SHA-512`
- `IOARRDATA_KAFKA_SSL_CERTFILE`, `IOARRDATA_KAFKA_SSL_KEYFILE` (identidad TLS de cliente opcional fuera del perfil estándar)
- `IOARRDATA_GPS_KAFKA_TOPIC`, `IOARRDATA_GPS_KAFKA_GROUP_ID`, `IOARRDATA_SENSOR_KAFKA_TOPIC`, `IOARRDATA_SENSOR_KAFKA_GROUP_ID`
- `SENTRY_DSN`, `SENTRY_ENVIRONMENT`, `SENTRY_TRACES_SAMPLE_RATE`, `SENTRY_SEND_DEFAULT_PII`
- `DJANGO_SECURE_SSL_REDIRECT`, `DJANGO_SECURE_HSTS_INCLUDE_SUBDOMAINS`, `DJANGO_SECURE_HSTS_PRELOAD` → `true`
- `DJANGO_SECURE_HSTS_SECONDS` → `31536000`

En producción se exige `DJANGO_DEBUG=false`. El arranque rechaza valores no válidos.

- `DATABASE_CONN_MAX_AGE`, `DJANGO_SECURE_HSTS_SECONDS` — enteros no negativos.
- `SENTRY_TRACES_SAMPLE_RATE` — `0` ≤ tasa ≤ `1`.

## Operación

- `/metrics/` — métricas compatibles con Prometheus.
- Aplica las migraciones de cada capa antes de admitir tráfico.
- Usa la plantilla vacía `.env.example` en local. Inyecta los secretos de producción sin archivos persistentes.
- `docker-compose.dev.yml`, `docker-compose.staging.yml` — vacíos, sin cambios de configuración.
