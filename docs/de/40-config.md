# Einstellungen, Versionen und Befehle

[ArchiDEAL](README.md) · [Français](../fr/40-config.md) · [English](../en/40-config.md) · **Deutsch** · [Nederlands](../nl/40-config.md) · [Español](../es/40-config.md) · [Português](../pt/40-config.md)

## A · `.env`

| Variable | Verwendung |
| --- | --- |
| `ARCHIDEAL_HTTP_PORT` | Lokaler APISIX-Port, Standard 8080 |
| `ARCHIDEAL_IMAGE_TAG` | Lokales Build-Tag |
| `APISIX_ADMIN_KEY` | Einrichtung und Routenverwaltung |
| `VERNEMQ_DISTRIBUTED_COOKIE`, `VERNEMQ_ADMIN_PASSWORD` | Interne Identität und MQTT-Testclient |
| `DEALIOT_REGISTRY_DATABASE_PASSWORD` | Eigene Registerdatenbank |
| `CORE_`, `GPS_`, `SENSOR_` | Jeder Dienst hat eigene `DATABASE_PASSWORD` und `DJANGO_SECRET_KEY` |
| `DEALDATA_INGEST_TOKEN` | Automatisierte HTTP-Eingabe |
| `DEALHOST_API_TOKENS`, `DEALHOST_ADMIN_API_TOKENS` | Dienst- und Administrationsrechte trennen |

## B · `components/DEALIoT/.env`

| Variable | Rolle |
| --- | --- |
| `RUSTFS_ACCESS_KEY`, `RUSTFS_SECRET_KEY` | Zwei getrennte Zufallswerte der lokalen S3-Clients |
| `MQTT_TOPICS`, `WILDFI_TOPIC_PREFIXES` | Abonnements und Gerätepräfixe |
| `AIRFLOW_FERNET_KEY`, `AIRFLOW_JWT_SECRET` | Airflow-Verschlüsselung und Tokensignatur |
| `ACME_EMAIL`, `STORAGE_BASE_DOMAIN` | Caddy-TLS für `storage.<domain>` |
| `S3_ENDPOINT_URL` | Interner Endpunkt für Airflow und Beam, `http://rustfs:9000` |

## Prüfbare Versionen

| Umgebung | Software | Datei |
| --- | --- | --- |
| A | Kafka 4.4.0 · VerneMQ 2.2.1 · PostgreSQL 19.0 · Valkey 9.2.2 · NATS 2.15.3 | `compose.yaml` |
| A / C | APISIX 3.21.0 · Wolfi · SAML 0.2.7 | `deploy/apisix-runtime/Dockerfile` |
| B | RustFS 1.0.7 · HAProxy 3.4.9 · Flink 2.2.2 | `components/DEALIoT/docker-compose.yml` |
| B | PostgreSQL 19.0 · PostGIS 3.7 · TimescaleDB 2.33.0-dev | `components/DEALIoT/README.md` |

TimescaleDB ist ein per Commit und Prüfsumme fixierter Entwicklungsstand. Die drei Patroni-Knoten nutzen dasselbe Image. Prüfen Sie die Erweiterungen vor einer Betriebsentscheidung mit Testdaten.

## Änderungen prüfen

Führen Sie unter Linux mit Testabhängigkeiten und Node.js die passenden Prüfungen aus. `make test-interface` installiert Abhängigkeiten aus der npm-Sperrdatei neu.

```bash
python -m unittest discover -s tests -p 'test_*.py'
make test-iot
make test-interface
```

---

← [Übung 6 · Wiederherstellungspunkt wählen](35-release.md) · [ArchiDEAL](README.md) · [Sicherung und Wiederherstellung](41-recovery.md) →
