# Parámetros, versiones y comandos

[IoARR](README.md) · [Français](../fr/40-config.md) · [English](../en/40-config.md) · [Deutsch](../de/40-config.md) · [Nederlands](../nl/40-config.md) · **Español** · [Português](../pt/40-config.md)

Antes de cambiar un puerto o una contraseña, comprueba qué entorno has iniciado. El entorno de los cuatro componentes lee el archivo `.env` de la raíz del repositorio. Los ejercicios de Flink y RustFS usan otro archivo en `components/IoARRIoT`.

## A · `.env`

| Variable | Uso |
| --- | --- |
| `IOARR_HTTP_PORT` | Puerto local APISIX, por defecto 8080 |
| `IOARR_IMAGE_TAG` | Etiqueta de compilación local |
| `APISIX_ADMIN_KEY` | Inicio y publicación de rutas |
| `VERNEMQ_DISTRIBUTED_COOKIE`, `VERNEMQ_ADMIN_PASSWORD` | Identidad interna y cliente MQTT de prueba |
| `IOARRIOT_REGISTRY_DATABASE_PASSWORD` | Base de datos del registro |
| `CORE_`, `GPS_`, `SENSOR_` | Cada servicio tiene sus propios `DATABASE_PASSWORD` y `DJANGO_SECRET_KEY` |
| `IOARRDATA_INGEST_TOKEN` | Ingesta HTTP automática |
| `IOARRHOST_API_TOKENS`, `IOARRHOST_ADMIN_API_TOKENS` | Separar servicio y administración |

## B · `components/IoARRIoT/.env`

| Variable | Función |
| --- | --- |
| `RUSTFS_ACCESS_KEY`, `RUSTFS_SECRET_KEY` | Dos valores aleatorios distintos compartidos por clientes S3 locales |
| `MQTT_TOPICS`, `WILDFI_TOPIC_PREFIXES` | Suscripciones y prefijos de dispositivos |
| `AIRFLOW_FERNET_KEY`, `AIRFLOW_JWT_SECRET` | Cifrado Airflow y firma de tokens |
| `ACME_EMAIL`, `STORAGE_BASE_DOMAIN` | TLS de Caddy en `storage.<domain>` |
| `S3_ENDPOINT_URL` | Dirección interna para Airflow y Beam, `http://rustfs:9000` |

## Claves de los certificados TLS

Los nuevos certificados usan ECDSA P-384 de forma predeterminada. En Kubernetes, el Ingress solicita a cert-manager una clave ECDSA de 384 bits. Caddy usa `key_type p384` para el acceso a RustFS. Si falta la clave o el certificado, APISIX genera un certificado de respaldo autofirmado con OpenSSL y la curva `secp384r1`. Al reiniciarse, conserva la clave y el certificado existentes.

## Versiones verificables

| Entorno | Software | Archivo |
| --- | --- | --- |
| A | Kafka 4.4.0 · VerneMQ 2.2.1 · PostgreSQL 19.0 · Valkey 9.2.2 · NATS 2.15.3 | `compose.yaml` |
| A / C | APISIX 3.21.0 · Wolfi · SAML 0.2.7 | `deploy/apisix-runtime/Dockerfile` |
| B | RustFS 1.0.7 · HAProxy 3.4.9 · Flink 2.2.2 | `components/IoARRIoT/docker-compose.yml` |
| B | PostgreSQL 19.0 · PostGIS 3.7 · TimescaleDB 2.33.0-dev | `components/IoARRIoT/README.md` |

TimescaleDB es una versión de desarrollo fijada por commit y suma de verificación. Los tres nodos Patroni comparten imagen. Comprueba las extensiones con datos de prueba antes de decidir su uso.

## Comprobaciones de contribución

En Linux con dependencias de prueba y Node.js ejecuta las comprobaciones pertinentes. `make test-interface` reinstala dependencias según el archivo de bloqueo npm.

```bash
python -m unittest discover -s tests -p 'test_*.py'
make test-iot
make test-interface
```

## Ejecutar las pruebas en Windows con PowerShell

Abre PowerShell en la raíz del repositorio y activa un entorno virtual con Python 3.14. Instala Git para Windows si hace falta. Las pruebas comprueban la sintaxis de los scripts con Git Bash y simulan las respuestas de Cosign. Puedes ejecutarlas sin un clúster.

```powershell
python -m pip install PyYAML
python -m unittest discover -s tests -q
Push-Location components/IoARRIoT
try {
    python -m unittest discover -s tests/unit -q
    python -m unittest -q tests/integration/test_platform_integration.py tests/deployment/test_deployment_readiness.py tests/test_application_smoke.py
} finally {
    Pop-Location
}
```

Para probar los servicios con Docker, sigue la [primera sesión](10-start.md).

---

← [Práctica 6 · Elegir un punto de recuperación](35-release.md) · [IoARR](README.md) · [Copia y recuperación](41-recovery.md) →
