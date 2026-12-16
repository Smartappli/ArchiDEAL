# Instellingen, versies en opdrachten

[IoARR](README.md) · [Français](../fr/40-config.md) · [English](../en/40-config.md) · [Deutsch](../de/40-config.md) · **Nederlands** · [Español](../es/40-config.md) · [Português](../pt/40-config.md)

## A · `.env`

| Variabele | Gebruik |
| --- | --- |
| `IOARR_HTTP_PORT` | Lokale APISIX-poort, standaard 8080 |
| `IOARR_IMAGE_TAG` | Lokale buildtag |
| `APISIX_ADMIN_KEY` | Initialisatie en routepublicatie |
| `VERNEMQ_DISTRIBUTED_COOKIE`, `VERNEMQ_ADMIN_PASSWORD` | Interne identiteit en MQTT-testclient |
| `IOARRIOT_REGISTRY_DATABASE_PASSWORD` | Aparte registerdatabase |
| `CORE_`, `GPS_`, `SENSOR_` | Elke dienst heeft een eigen `DATABASE_PASSWORD` en `DJANGO_SECRET_KEY` |
| `IOARRDATA_INGEST_TOKEN` | Geautomatiseerde HTTP-invoer |
| `IOARRHOST_API_TOKENS`, `IOARRHOST_ADMIN_API_TOKENS` | Dienst- en beheerrechten scheiden |

## B · `components/IoARRIoT/.env`

| Variabele | Rol |
| --- | --- |
| `RUSTFS_ACCESS_KEY`, `RUSTFS_SECRET_KEY` | Twee verschillende willekeurige waarden voor lokale S3-clients |
| `MQTT_TOPICS`, `WILDFI_TOPIC_PREFIXES` | Abonnementen en apparaatvoorvoegsels |
| `AIRFLOW_FERNET_KEY`, `AIRFLOW_JWT_SECRET` | Airflow-versleuteling en tokenondertekening |
| `ACME_EMAIL`, `STORAGE_BASE_DOMAIN` | Caddy-TLS op `storage.<domain>` |
| `S3_ENDPOINT_URL` | Intern adres voor Airflow en Beam, `http://rustfs:9000` |

## Sleutels voor TLS-certificaten

Nieuwe certificaten gebruiken standaard ECDSA P-384. In Kubernetes vraagt de Ingress bij cert-manager een ECDSA-sleutel van 384 bits aan. Caddy gebruikt `key_type p384` voor het RustFS-eindpunt. Als de sleutel of het certificaat ontbreekt, maakt APISIX met OpenSSL en `secp384r1` een zelfondertekend reservecertificaat aan. Bij een herstart behoudt APISIX de bestaande sleutel en het certificaat.

## Controleerbare versies

| Omgeving | Software | Bestand |
| --- | --- | --- |
| A | Kafka 4.4.0 · VerneMQ 2.2.1 · PostgreSQL 19.0 · Valkey 9.2.2 · NATS 2.15.3 | `compose.yaml` |
| A / C | APISIX 3.21.0 · Wolfi · SAML 0.2.7 | `deploy/apisix-runtime/Dockerfile` |
| B | RustFS 1.0.7 · HAProxy 3.4.9 · Flink 2.2.2 | `components/IoARRIoT/docker-compose.yml` |
| B | PostgreSQL 19.0 · PostGIS 3.7 · TimescaleDB 2.33.0-dev | `components/IoARRIoT/README.md` |

TimescaleDB is een ontwikkelversie vastgelegd met commit en controlesom. De drie Patroni-knooppunten delen het image. Test de uitbreidingen met testgegevens vóór ingebruikname.

## Bijdragen controleren

Voer op Linux met testafhankelijkheden en Node.js de juiste controles uit. `make test-interface` installeert afhankelijkheden opnieuw uit het npm-lockbestand.

```bash
python -m unittest discover -s tests -p 'test_*.py'
make test-iot
make test-interface
```

---

← [Practicum 6 · Een herstelpunt kiezen](35-release.md) · [IoARR](README.md) · [Back-up en herstel](41-recovery.md) →
