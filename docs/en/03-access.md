# Access, routes and isolation

[IoARR](README.md) · [Français](../fr/03-access.md) · **English** · [Deutsch](../de/03-access.md) · [Nederlands](../nl/03-access.md) · [Español](../es/03-access.md) · [Português](../pt/03-access.md)

The home page opens, but can you read the sensor data? Make the next seven requests without signing in. The last response tells you whether the data service protects the readings.

## Trace a browser request

Run these blocks after step 3 of the first session in the terminal containing `base`. Compare health endpoints with the protected collection.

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

Expect six `200` responses and then `403` in the compact stack. APISIX strips the module prefix. For instance `/ioarriot/healthz` becomes `/healthz`. The original scheme travels in `X-Forwarded-Proto`.

```bash
docker compose config --services
docker compose config --networks
docker compose port apisix 9080
```

| Local network | Purpose | Examples |
| --- | --- | --- |
| `edge` | Web entry | APISIX, IoARRInterface |
| `api` | Internal requests | APISIX, IoARRData |
| `event` | Event transport | Kafka, IoARRIoT |
| `ingest` | MQTT intake | VerneMQ, IoARRIoT |
| `data` | Persistence | IoARRData, PostgreSQL |
| `host` | Module control | IoARRHost, NATS, Valkey, etcd |

## Publishing routes

`apisix-bootstrap` installs the initial routes in traditional mode with etcd. IoARRHost can then publish non-overlapping `module-` routes. Even a matching upstream cannot take over a reserved route. Dynamic revocation remains unavailable. Avoid irreversible publication experiments in shared environments.

[First local session](10-start.md) · [Prepare a release decision](05-production.md)

---

← [Identity, validation and storage](02-contracts.md) · [IoARR](README.md) · [Monitor from browser to PostgreSQL](04-operations.md) →
