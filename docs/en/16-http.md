# Integrate a GPS source over HTTP

[IoARR](README.md) · [Français](../fr/16-http.md) · **English** · [Deutsch](../de/16-http.md) · [Nederlands](../nl/16-http.md) · [Español](../es/16-http.md) · [Português](../pt/16-http.md)

**A · 10 min** — Your collector has already decoded a GPS position. What happens if it repeats the HTTP request after a timeout? Check the routes as in the [first session](10-start.md), then send a synthetic position through APISIX. The test stores it on the local GPS volume.

## 1. Choose a contract

| POST | Specific fields |
| --- | --- |
| `/ioarrdata/gps/api/ingest/wildfi/gps/` | `latitude`, `longitude` |
| `/ioarrdata/sensor/api/ingest/wildfi/sensor/` | `payload` (JSON) |

Both routes require `device_id` and an ISO 8601 `timestamp`. Use the `X-IOARRDATA-INGEST-TOKEN` header for ingestion. This token cannot list events or administer metadata.

## 2. Simulate a retry

```bash
set -a
source .env
set +a
python - <<'PY'
from datetime import datetime, timezone
import json, os, uuid
from urllib.request import Request, urlopen

url = ("http://127.0.0.1:" + os.environ["IOARR_HTTP_PORT"]
       + "/ioarrdata/gps/api/ingest/wildfi/gps/")
uid = uuid.uuid4().hex
device = "lab-" + uid
payload = {
    "device_id": device, "source": "ioarr-lab", "event_id": "gps-" + uid,
    "timestamp": datetime.now(timezone.utc).isoformat(),
    "mqtt_topic": f"wildfi/{device}/gps",
    "latitude": 50.6333, "longitude": 5.5667, "payload": {"fix": 3},
}
headers = {"Content-Type": "application/json",
           "X-IOARRDATA-INGEST-TOKEN": os.environ["IOARRDATA_INGEST_TOKEN"]}
body = json.dumps(payload).encode()
for expected in [(201, False), (200, True)]:
    with urlopen(Request(url, data=body, headers=headers), timeout=15) as result:
        response = json.load(result)
        actual = (result.status, response["duplicate"])
        print(actual, response["event_id"])
        assert actual == expected
        assert response["event_id"] == payload["event_id"]
PY
```

## 3. Check the responses

```mermaid
sequenceDiagram
    participant P as Collector
    participant A as APISIX
    participant D as IoARRData
    P->>A: POST gps
    A->>D: event_id
    D-->>P: 201 duplicate=false
    P->>A: Same payload
    A->>D: event_id
    D-->>P: 200 duplicate=true
```

The IDs must match. Running the whole block again generates a fresh ID. For `403` compare client and service configuration without printing the token. Use the separate publishing tutorial to test MQTT.

[Publish a location and a temperature](12-events.md) · [Identity, validation and storage](02-contracts.md)

---

← [Inspect Kubernetes without deploying](15-render.md) · [IoARR](README.md) · [Workshop · Accept a field station](20-field.md) →
