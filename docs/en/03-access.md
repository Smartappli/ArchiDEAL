# Access, routes and isolation

[ArchiDEAL](README.md) · [Français](../fr/03-access.md) · **English** · [Deutsch](../de/03-access.md) · [Nederlands](../nl/03-access.md) · [Español](../es/03-access.md) · [Português](../pt/03-access.md)

## Trace a browser request

Run these blocks after step 3 of the first session in the terminal containing `base`. Compare health endpoints with the protected collection.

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

Expect six `200` responses and then `403` in the compact stack. APISIX strips the module prefix. For instance `/dealiot/healthz` becomes `/healthz`. The original scheme travels in `X-Forwarded-Proto`.

```bash
docker compose config --services
docker compose config --networks
docker compose port apisix 9080
```

| Local network | Purpose | Examples |
| --- | --- | --- |
| `edge` | Web entry | APISIX, DEALInterface |
| `api` | Internal requests | APISIX, DEALData |
| `event` | Event transport | Kafka, DEALIoT |
| `ingest` | MQTT intake | VerneMQ, DEALIoT |
| `data` | Persistence | DEALData, PostgreSQL |
| `host` | Module control | DEALHost, NATS, Valkey, etcd |

## Publishing routes

`apisix-bootstrap` installs the initial routes in traditional mode with etcd. DEALHost can then publish non-overlapping `module-` routes. Even a matching upstream cannot take over a reserved route. Dynamic revocation remains unavailable. Avoid irreversible publication experiments in shared environments.

[First local session](10-start.md) · [Prepare a release decision](05-production.md)

---

← [Identity, validation and storage](02-contracts.md) · [ArchiDEAL](README.md) · [Monitor from browser to PostgreSQL](04-operations.md) →
