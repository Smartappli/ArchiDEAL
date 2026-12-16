# Parámetros, versiones y comandos

[ArchiDEAL](README.md) · [Français](../fr/40-config.md) · [English](../en/40-config.md) · [Deutsch](../de/40-config.md) · [Nederlands](../nl/40-config.md) · **Español** · [Português](../pt/40-config.md)

## A · `.env`

| Variable | Uso |
| --- | --- |
| `ARCHIDEAL_HTTP_PORT` | Puerto local APISIX, por defecto 8080 |
| `ARCHIDEAL_IMAGE_TAG` | Etiqueta de compilación local |
| `APISIX_ADMIN_KEY` | Inicio y publicación de rutas |
| `VERNEMQ_DISTRIBUTED_COOKIE`, `VERNEMQ_ADMIN_PASSWORD` | Identidad interna y cliente MQTT de prueba |
| `DEALIOT_REGISTRY_DATABASE_PASSWORD` | Base de datos del registro |
| `CORE_`, `GPS_`, `SENSOR_` | Cada servicio tiene sus propios `DATABASE_PASSWORD` y `DJANGO_SECRET_KEY` |
| `DEALDATA_INGEST_TOKEN` | Ingesta HTTP automática |
| `DEALHOST_API_TOKENS`, `DEALHOST_ADMIN_API_TOKENS` | Separar servicio y administración |

## B · `components/DEALIoT/.env`

| Variable | Función |
| --- | --- |
| `RUSTFS_ACCESS_KEY`, `RUSTFS_SECRET_KEY` | Dos valores aleatorios distintos compartidos por clientes S3 locales |
| `MQTT_TOPICS`, `WILDFI_TOPIC_PREFIXES` | Suscripciones y prefijos de dispositivos |
| `AIRFLOW_FERNET_KEY`, `AIRFLOW_JWT_SECRET` | Cifrado Airflow y firma de tokens |
| `ACME_EMAIL`, `STORAGE_BASE_DOMAIN` | TLS de Caddy en `storage.<domain>` |
| `S3_ENDPOINT_URL` | Dirección interna para Airflow y Beam, `http://rustfs:9000` |

## Versiones verificables

| Entorno | Software | Archivo |
| --- | --- | --- |
| A | Kafka 4.4.0 · VerneMQ 2.2.1 · PostgreSQL 19.0 · Valkey 9.2.2 · NATS 2.15.3 | `compose.yaml` |
| A / C | APISIX 3.21.0 · Wolfi · SAML 0.2.7 | `deploy/apisix-runtime/Dockerfile` |
| B | RustFS 1.0.7 · HAProxy 3.4.9 · Flink 2.2.2 | `components/DEALIoT/docker-compose.yml` |
| B | PostgreSQL 19.0 · PostGIS 3.7 · TimescaleDB 2.33.0-dev | `components/DEALIoT/README.md` |

TimescaleDB es una versión de desarrollo fijada por commit y suma de verificación. Los tres nodos Patroni comparten imagen. Comprueba las extensiones con datos de prueba antes de decidir su uso.

## Comprobaciones de contribución

En Linux con dependencias de prueba y Node.js ejecuta las comprobaciones pertinentes. `make test-interface` reinstala dependencias según el archivo de bloqueo npm.

```bash
python -m unittest discover -s tests -p 'test_*.py'
make test-iot
make test-interface
```

---

← [Práctica 6 · Elegir un punto de recuperación](35-release.md) · [ArchiDEAL](README.md) · [Copia y recuperación](41-recovery.md) →
