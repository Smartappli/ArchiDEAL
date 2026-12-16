# Zugriff, Routen und Isolation

[ArchiDEAL](README.md) · [Français](../fr/03-access.md) · [English](../en/03-access.md) · **Deutsch** · [Nederlands](../nl/03-access.md) · [Español](../es/03-access.md) · [Português](../pt/03-access.md)

## Browseranfrage verfolgen

Führen Sie die Blöcke nach Schritt 3 im Terminal mit `base` aus. Vergleichen Sie die Zustandsabfragen mit dem geschützten Datenabruf.

```bash
for path in / /dealhost/api/gateway/health/ready/ /dealiot/healthz \
  /dealdata/core/health/ready/ /dealdata/gps/health/ready/ \
  /dealdata/sensor/health/ready/; do
  curl -sS -o /dev/null -w "%{http_code} $path\n" "$base$path"
done
```

```bash
curl -sS -o /dev/null -w '%{http_code}\n' "$base/dealdata/sensor/api/wildfi/sensor/"
```

Erwarten Sie lokal sechsmal `200` und dann `403`. APISIX entfernt das Modulpräfix. So wird `/dealiot/healthz` zu `/healthz`. Das ursprüngliche Protokoll steht in `X-Forwarded-Proto`.

```bash
docker compose config --services
docker compose config --networks
docker compose port apisix 9080
```

| Lokales Netz | Aufgabe | Beispiele |
| --- | --- | --- |
| `edge` | Webzugang | APISIX, DEALInterface |
| `api` | Interne Aufrufe | APISIX, DEALData |
| `event` | Ereignistransport | Kafka, DEALIoT |
| `ingest` | MQTT-Eingang | VerneMQ, DEALIoT |
| `data` | Speicherung | DEALData, PostgreSQL |
| `host` | Modulsteuerung | DEALHost, NATS, Valkey, etcd |

## Routen veröffentlichen

`apisix-bootstrap` richtet die ersten Routen im traditionellen Modus mit etcd ein. DEALHost darf überschneidungsfreie `module-`-Routen ergänzen. Auch ein identisches Ziel erlaubt keine Übernahme reservierter Routen. Dynamischer Widerruf fehlt. Vermeiden Sie dauerhafte Testveröffentlichungen in gemeinsam genutzten Umgebungen.

[Erster lokaler Start](10-start.md) · [Produktionsfreigabe vorbereiten](05-production.md)

---

← [Identität, Prüfung und Speicherung](02-contracts.md) · [ArchiDEAL](README.md) · [Überwachung vom Browser bis PostgreSQL](04-operations.md) →
