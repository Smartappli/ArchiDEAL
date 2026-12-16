# Settings, versions and commands

[IoARR](README.md) · [Français](../fr/40-config.md) · **English** · [Deutsch](../de/40-config.md) · [Nederlands](../nl/40-config.md) · [Español](../es/40-config.md) · [Português](../pt/40-config.md)

Before you change a port or a password, check which stack you started. The four-component setup reads `.env` at the root of the repository. The Flink and RustFS exercises read a separate file in `components/IoARRIoT`.

## A · `.env`

| Variable | Use |
| --- | --- |
| `IOARR_HTTP_PORT` | Local APISIX port, default 8080 |
| `IOARR_IMAGE_TAG` | Local build tag |
| `APISIX_ADMIN_KEY` | Bootstrap and route publication |
| `VERNEMQ_DISTRIBUTED_COOKIE`, `VERNEMQ_ADMIN_PASSWORD` | Internal identity and test MQTT client |
| `IOARRIOT_REGISTRY_DATABASE_PASSWORD` | Dedicated registry database |
| `CORE_`, `GPS_`, `SENSOR_` | Each service owns its `DATABASE_PASSWORD` and `DJANGO_SECRET_KEY` |
| `IOARRDATA_INGEST_TOKEN` | Automated HTTP ingestion |
| `IOARRHOST_API_TOKENS`, `IOARRHOST_ADMIN_API_TOKENS` | Separate service and administration access |

## B · `components/IoARRIoT/.env`

| Variable | Role |
| --- | --- |
| `RUSTFS_ACCESS_KEY`, `RUSTFS_SECRET_KEY` | Two distinct random values shared by local S3 clients |
| `MQTT_TOPICS`, `WILDFI_TOPIC_PREFIXES` | Subscriptions and device prefixes |
| `AIRFLOW_FERNET_KEY`, `AIRFLOW_JWT_SECRET` | Airflow encryption and token signing |
| `ACME_EMAIL`, `STORAGE_BASE_DOMAIN` | Caddy TLS on `storage.<domain>` |
| `S3_ENDPOINT_URL` | Internal Airflow and Beam endpoint, `http://rustfs:9000` |

## TLS certificate keys

New certificates use ECDSA P-384 by default. In Kubernetes, the Ingress asks cert-manager for a 384-bit ECDSA key. Caddy uses `key_type p384` for the RustFS endpoint. APISIX uses OpenSSL with `secp384r1` to generate its self-signed fallback certificate if either the key or the certificate is missing. It reuses an existing key and certificate on restart.

## Verifiable versions

| Stack | Software | File |
| --- | --- | --- |
| A | Kafka 4.4.0 · VerneMQ 2.2.1 · PostgreSQL 19.0 · Valkey 9.2.2 · NATS 2.15.3 | `compose.yaml` |
| A / C | APISIX 3.21.0 · Wolfi · SAML 0.2.7 | `deploy/apisix-runtime/Dockerfile` |
| B | RustFS 1.0.7 · HAProxy 3.4.9 · Flink 2.2.2 | `components/IoARRIoT/docker-compose.yml` |
| B | PostgreSQL 19.0 · PostGIS 3.7 · TimescaleDB 2.33.0-dev | `components/IoARRIoT/README.md` |

TimescaleDB is a development snapshot pinned by commit and checksum. The three Patroni nodes share the image. Test extension compatibility with sample data before making operational decisions.

## Contribution checks

On Linux with test dependencies and Node.js installed, run the relevant checks. `make test-interface` reinstalls dependencies from the npm lockfile.

```bash
python -m unittest discover -s tests -p 'test_*.py'
make test-iot
make test-interface
```

## Run the checks in Windows PowerShell

Open PowerShell at the repository root with a Python 3.14 virtual environment active and Git for Windows installed. These checks use Git Bash for shell syntax and a local test double for Cosign. You can run them without a cluster.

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

For the full Docker walkthrough, use the [first session](10-start.md).

---

← [Lab 6 · Select a recovery point](35-release.md) · [IoARR](README.md) · [Backup and recovery](41-recovery.md) →
