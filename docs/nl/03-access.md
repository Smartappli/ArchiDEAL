# Toegang, routes en isolatie

[ArchiDEAL](README.md) · [Français](../fr/03-access.md) · [English](../en/03-access.md) · [Deutsch](../de/03-access.md) · **Nederlands** · [Español](../es/03-access.md) · [Português](../pt/03-access.md)

## Een browserverzoek volgen

Voer deze blokken na stap 3 uit in de terminal met `base`. Vergelijk de statusroutes met de beveiligde verzameling.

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

Verwacht lokaal zes keer `200` en dan `403`. APISIX verwijdert het modulevoorvoegsel. Zo wordt `/dealiot/healthz` omgezet in `/healthz`. Het oorspronkelijke protocol staat in `X-Forwarded-Proto`.

```bash
docker compose config --services
docker compose config --networks
docker compose port apisix 9080
```

| Lokaal netwerk | Functie | Voorbeelden |
| --- | --- | --- |
| `edge` | Webingang | APISIX, DEALInterface |
| `api` | Interne aanroepen | APISIX, DEALData |
| `event` | Gebeurtenisvervoer | Kafka, DEALIoT |
| `ingest` | MQTT-inname | VerneMQ, DEALIoT |
| `data` | Opslag | DEALData, PostgreSQL |
| `host` | Modulebeheer | DEALHost, NATS, Valkey, etcd |

## Routes publiceren

`apisix-bootstrap` installeert de eerste routes in traditionele modus met etcd. DEALHost kan daarna niet-overlappende `module-`-routes publiceren. Ook bij hetzelfde doel blijven gereserveerde routes beschermd. Dynamisch intrekken is nog niet mogelijk. Vermijd blijvende testpublicaties in gedeelde omgevingen.

[Eerste lokale sessie](10-start.md) · [Een productiebesluit voorbereiden](05-production.md)

---

← [Identiteit, validatie en opslag](02-contracts.md) · [ArchiDEAL](README.md) · [Bewaking van browser tot PostgreSQL](04-operations.md) →
