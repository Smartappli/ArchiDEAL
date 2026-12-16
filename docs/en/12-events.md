# Publish a location and a temperature

[IoARR](README.md) · [Français](../fr/12-events.md) · **English** · [Deutsch](../de/12-events.md) · [Nederlands](../nl/12-events.md) · [Español](../es/12-events.md) · [Português](../pt/12-events.md)

**A · 20 min** — Send a GPS position and a temperature, then send the same position again. You’ll use the two APIs to check what was stored.

Start the compact stack on a private test machine. Review `.env` before loading it. The MQTT client uses the demo password, so keep Bash tracing (`set -x`) off.

## 1. Produce two distinct events

```bash
set -a
source .env
set +a
id="b17-$(date +%s)"
stamp=$(date -u +%Y-%m-%dT%H:%M:%SZ)
gps=$(printf '{"message_id":"%s-g","timestamp":"%s","latitude":50.8503,"longitude":4.3517}' "$id" "$stamp")
sensor=$(printf '{"message_id":"%s-t","timestamp":"%s","sensor_type":"temperature","value":21.5,"unit":"celsius"}' "$id" "$stamp")
publish_lab() {
  docker compose --profile tools run --rm --no-deps -T mqtt-client \
    -h vernemq -p 1883 -u admin -P "$VERNEMQ_ADMIN_PASSWORD" \
    -q 1 -t "devices/$id/$1" -m "$2"
}
publish_lab gps "$gps"
publish_lab sensor "$sensor"
```

Both messages share a device and a UTC time. The `-g` and `-t` suffixes distinguish their identifiers. The temporary container reaches VerneMQ over the private `ingest` network.

```mermaid
flowchart TD
  D["Station B17"] --> G["devices/B17/gps"]
  D --> T["devices/B17/sensor"]
  G --> K[raw.gps] --> P[(GPS)]
  T --> S[raw.sensor] --> Q[(Sensor)]
  G -.-> R["Identical replay"]
  R -.-> K
```

## 2. Verify both reads

```bash
check_lab() {
  docker compose exec -T "ioarrdata-$1" python - \
    --compose-event-layer "$1" --device-id "$id" < scripts/check-architecture.py
}
check_lab gps
check_lab sensor
```

In the same terminal look for `ok: persisted gps event` and `ok: persisted sensor event` with the same identifier. The check tests anonymous rejection, reads each API via APISIX using a temporary local session and removes it afterwards.

## 3. Replay without changing identity

```bash
publish_lab gps "$gps"
check_lab gps
```

Keep `id`, `stamp` and `gps` intact. The check should find one position. Repeating step one would create a new station and invalidate the comparison.

[Identity, validation and storage](02-contracts.md) · [Workshop · Accept a field station](20-field.md) · [Lab 1 · How many readings?](30-replay.md)

---

← [Register a device without losing an edit](11-registry.md) · [IoARR](README.md) · [Retrieve an earlier object version](13-rustfs.md) →
