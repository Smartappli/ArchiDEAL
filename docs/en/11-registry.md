# Register a device without losing an edit

[IoARR](README.md) · [Français](../fr/11-registry.md) · **English** · [Deutsch](../de/11-registry.md) · [Nederlands](../nl/11-registry.md) · [Español](../es/11-registry.md) · [Português](../pt/11-registry.md)

**A · 15 min** — You open B17’s record to change its name. While you’re typing, a colleague activates the station. What happens when you save? Use one terminal to play both roles and keep the original revision handy.

```mermaid
sequenceDiagram
    participant A as Operator A
    participant R as Registry
    participant B as Operator B
    A->>R: POST B17
    R-->>A: 201 ETag "1"
    B->>R: GET B17
    R-->>B: 200 ETag "1"
    A->>R: PATCH If-Match "1"
    R-->>A: 200 ETag "2"
    B->>R: PATCH If-Match "1"
    R-->>B: 412 device_revision_conflict
```

## 1. Create a test record

```bash
set -a
source .env
set +a
base="http://127.0.0.1:$IOARR_HTTP_PORT"
collection="$base/ioarriot/api/devices"
id="b17-reg-$(date +%s)"
url="$collection/$id"
body=$(printf '{"device_id":"%s","display_name":"B17","kind":"sensor","status":"provisioning","labels":{"purpose":"lab"}}' "$id")
curl -si -H 'Content-Type: application/json' -d "$body" "$collection"
```

Check `201`, the `revision` field and the `ETag` header. Keep the quotes. If the identifier exists, choose another and restart with a test device.

## 2. Reproduce and resolve the conflict

```bash
update_lab() {
  curl -si -X PATCH -H 'Content-Type: application/json' \
    -H "If-Match: $1" -d "$2" "$url"
}
update_lab '"1"' '{"status":"active"}'
update_lab '"1"' '{"display_name":"B18"}'
curl -si "$url"
```

The second write must return `412`. The name stays B17 and the status is `active`. Fetch the record again, compare changes and decide whether the rename still makes sense. Discard it here.

## 3. Retire the test station

```bash
curl -si -X DELETE -H 'If-Match: "2"' "$url"
curl -si "$url"
```

Expect `204` and a third revision, then `404` on the subsequent read. Use the repository check to repeat the cycle with a fresh identifier.

```bash
set -a
source .env
set +a
device="lab-reg-$(date +%s)"
python scripts/check-device-registry.py --device-id "$device"
```

---

← [First local session](10-start.md) · [IoARR](README.md) · [Publish a location and a temperature](12-events.md) →
