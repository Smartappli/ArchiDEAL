# Einstellungen, Versionen und Befehle

[IoARR](README.md) · [Français](../fr/40-config.md) · [English](../en/40-config.md) · **Deutsch** · [Nederlands](../nl/40-config.md) · [Español](../es/40-config.md) · [Português](../pt/40-config.md)

Prüfen Sie vor einer Änderung an Port oder Passwort, welche Umgebung Sie gestartet haben. Die gemeinsame Umgebung der vier Komponenten liest `.env` im Hauptverzeichnis des Repositorys. Für die Flink- und RustFS-Übungen gilt eine eigene Datei in `components/IoARRIoT`.

## A · `.env`

| Variable | Verwendung |
| --- | --- |
| `IOARR_HTTP_PORT` | Lokaler APISIX-Port, Standard 8080 |
| `IOARR_IMAGE_TAG` | Lokales Build-Tag |
| `APISIX_ADMIN_KEY` | Einrichtung und Routenverwaltung |
| `VERNEMQ_DISTRIBUTED_COOKIE`, `VERNEMQ_ADMIN_PASSWORD` | Interne Identität und MQTT-Testclient |
| `IOARRIOT_REGISTRY_DATABASE_PASSWORD` | Eigene Registerdatenbank |
| `CORE_`, `GPS_`, `SENSOR_` | Jeder Dienst hat eigene `DATABASE_PASSWORD` und `DJANGO_SECRET_KEY` |
| `IOARRDATA_INGEST_TOKEN` | Automatisierte HTTP-Eingabe |
| `IOARRHOST_API_TOKENS`, `IOARRHOST_ADMIN_API_TOKENS` | Dienst- und Administrationsrechte trennen |

## B · `components/IoARRIoT/.env`

| Variable | Rolle |
| --- | --- |
| `RUSTFS_ACCESS_KEY`, `RUSTFS_SECRET_KEY` | Zwei getrennte Zufallswerte der lokalen S3-Clients |
| `MQTT_TOPICS`, `WILDFI_TOPIC_PREFIXES` | Abonnements und Gerätepräfixe |
| `AIRFLOW_FERNET_KEY`, `AIRFLOW_JWT_SECRET` | Airflow-Verschlüsselung und Tokensignatur |
| `ACME_EMAIL`, `STORAGE_BASE_DOMAIN` | Caddy-TLS für `storage.<domain>` |
| `S3_ENDPOINT_URL` | Interner Endpunkt für Airflow und Beam, `http://rustfs:9000` |

## Schlüssel für TLS-Zertifikate

Neue Zertifikate verwenden standardmäßig ECDSA P-384. In Kubernetes fordert der Ingress bei cert-manager einen ECDSA-Schlüssel mit 384 Bit an. Caddy verwendet `key_type p384` für den RustFS-Endpunkt. Fehlt der private Schlüssel oder das Zertifikat, erzeugt APISIX mit OpenSSL und `secp384r1` ein selbstsigniertes Ersatzzertifikat. Beim Neustart verwendet APISIX den vorhandenen Schlüssel und das Zertifikat weiter.

## Prüfbare Versionen

| Umgebung | Software | Datei |
| --- | --- | --- |
| A | Kafka 4.4.0 · VerneMQ 2.2.1 · PostgreSQL 19.0 · Valkey 9.2.2 · NATS 2.15.3 | `compose.yaml` |
| A / C | APISIX 3.21.0 · Wolfi · SAML 0.2.7 | `deploy/apisix-runtime/Dockerfile` |
| B | RustFS 1.0.7 · HAProxy 3.4.9 · Flink 2.2.2 | `components/IoARRIoT/docker-compose.yml` |
| B | PostgreSQL 19.0 · PostGIS 3.7 · TimescaleDB 2.33.0-dev | `components/IoARRIoT/README.md` |

TimescaleDB ist ein per Commit und Prüfsumme fixierter Entwicklungsstand. Die drei Patroni-Knoten nutzen dasselbe Image. Prüfen Sie die Erweiterungen vor einer Betriebsentscheidung mit Testdaten.

## Änderungen prüfen

Führen Sie unter Linux mit Testabhängigkeiten und Node.js die passenden Prüfungen aus. `make test-interface` installiert Abhängigkeiten aus der npm-Sperrdatei neu.

```bash
python -m unittest discover -s tests -p 'test_*.py'
make test-iot
make test-interface
```

## Tests unter Windows mit PowerShell ausführen

Öffnen Sie PowerShell im Hauptverzeichnis des Repositorys. Aktivieren Sie eine virtuelle Umgebung mit Python 3.14 und installieren Sie bei Bedarf Git für Windows. Die Tests prüfen die Skripte mit Git Bash und simulieren die Antworten von Cosign. Sie brauchen dafür keinen Cluster.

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

Die [erste Übung](10-start.md) führt Sie durch den vollständigen Test mit Docker.

---

← [Übung 6 · Wiederherstellungspunkt wählen](35-release.md) · [IoARR](README.md) · [Sicherung und Wiederherstellung](41-recovery.md) →
