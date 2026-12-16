# Toegang, routes en isolatie

[IoARR](README.md) · [Français](../fr/03-access.md) · [English](../en/03-access.md) · [Deutsch](../de/03-access.md) · **Nederlands** · [Español](../es/03-access.md) · [Português](../pt/03-access.md)

De startpagina opent. Kunt u nu ook de meetgegevens bekijken? Verstuur de volgende zeven verzoeken zonder u aan te melden. Uit het laatste antwoord blijkt of de dienst de metingen afschermt.

## Een browserverzoek volgen

Voer deze blokken na stap 3 uit in de terminal met `base`. Vergelijk de statusroutes met de beveiligde verzameling.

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

Verwacht lokaal zes keer `200` en dan `403`. APISIX verwijdert het modulevoorvoegsel. Zo wordt `/ioarriot/healthz` omgezet in `/healthz`. Het oorspronkelijke protocol staat in `X-Forwarded-Proto`.

```bash
docker compose config --services
docker compose config --networks
docker compose port apisix 9080
```

| Lokaal netwerk | Functie | Voorbeelden |
| --- | --- | --- |
| `edge` | Webingang | APISIX, IoARRInterface |
| `api` | Interne aanroepen | APISIX, IoARRData |
| `event` | Gebeurtenisvervoer | Kafka, IoARRIoT |
| `ingest` | MQTT-inname | VerneMQ, IoARRIoT |
| `data` | Opslag | IoARRData, PostgreSQL |
| `host` | Modulebeheer | IoARRHost, NATS, Valkey, etcd |

## Routes publiceren

`apisix-bootstrap` installeert de eerste routes in traditionele modus met etcd. IoARRHost kan daarna niet-overlappende `module-`-routes publiceren. Ook bij hetzelfde doel blijven gereserveerde routes beschermd. Dynamisch intrekken is nog niet mogelijk. Vermijd blijvende testpublicaties in gedeelde omgevingen.

[Eerste lokale sessie](10-start.md) · [Een productiebesluit voorbereiden](05-production.md)

---

← [Identiteit, validatie en opslag](02-contracts.md) · [IoARR](README.md) · [Bewaking van browser tot PostgreSQL](04-operations.md) →
