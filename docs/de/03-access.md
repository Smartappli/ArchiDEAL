# Zugriff, Routen und Isolation

[IoARR](README.md) · [Français](../fr/03-access.md) · [English](../en/03-access.md) · **Deutsch** · [Nederlands](../nl/03-access.md) · [Español](../es/03-access.md) · [Português](../pt/03-access.md)

Die Startseite öffnet sich. Dürfen Sie damit auch die Messwerte lesen? Senden Sie die sieben folgenden Anfragen ohne Anmeldung. An der letzten Antwort erkennen Sie, ob der Dienst den Zugriff auf die Messwerte einschränkt.

## Browseranfrage verfolgen

Führen Sie die Blöcke nach Schritt 3 im Terminal mit `base` aus. Vergleichen Sie die Zustandsabfragen mit dem geschützten Datenabruf.

```bash
for path in / /ioarrhost/api/gateway/health/ready/ /ioarriot/healthz \
  /ioarrdata/core/health/ready/ /ioarrdata/gps/health/ready/ \
  /ioarrdata/sensor/health/ready/; do
  curl -sS -o /dev/null -w "%{http_code} $path\n" "$base$path"
done
```

```bash
curl -sS -o /dev/null -w '%{http_code}\n' "$base/ioarrdata/sensor/api/wildfi/sensor/"
```

Erwarten Sie lokal sechsmal `200` und dann `403`. APISIX entfernt das Modulpräfix. So wird `/ioarriot/healthz` zu `/healthz`. Das ursprüngliche Protokoll steht in `X-Forwarded-Proto`.

```bash
docker compose config --services
docker compose config --networks
docker compose port apisix 9080
```

| Lokales Netz | Aufgabe | Beispiele |
| --- | --- | --- |
| `edge` | Webzugang | APISIX, IoARRInterface |
| `api` | Interne Aufrufe | APISIX, IoARRData |
| `event` | Ereignistransport | Kafka, IoARRIoT |
| `ingest` | MQTT-Eingang | VerneMQ, IoARRIoT |
| `data` | Speicherung | IoARRData, PostgreSQL |
| `host` | Modulsteuerung | IoARRHost, NATS, Valkey, etcd |

## Routen veröffentlichen

`apisix-bootstrap` richtet die ersten Routen im traditionellen Modus mit etcd ein. IoARRHost darf überschneidungsfreie `module-`-Routen ergänzen. Auch ein identisches Ziel erlaubt keine Übernahme reservierter Routen. Dynamischer Widerruf fehlt. Vermeiden Sie dauerhafte Testveröffentlichungen in gemeinsam genutzten Umgebungen.

[Erster lokaler Start](10-start.md) · [Produktionsfreigabe vorbereiten](05-production.md)

---

← [Identität, Prüfung und Speicherung](02-contracts.md) · [IoARR](README.md) · [Überwachung vom Browser bis PostgreSQL](04-operations.md) →
