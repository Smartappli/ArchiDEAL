# Een gps-bron koppelen via HTTP

[IoARR](README.md) · [Français](../fr/16-http.md) · [English](../en/16-http.md) · [Deutsch](../de/16-http.md) · **Nederlands** · [Español](../es/16-http.md) · [Português](../pt/16-http.md)

**A · 10 min** — De gegevenscollector heeft al een gps-positie gedecodeerd. Wat gebeurt er als hij na een time-out het HTTP-verzoek herhaalt? Controleer de routes zoals in de [eerste oefening](10-start.md) en stuur een fictieve positie via APISIX. De test slaat die op het lokale gps-volume op.

## 1. Kies het contract

| POST | Specifieke velden |
| --- | --- |
| `/ioarrdata/gps/api/ingest/wildfi/gps/` | `latitude`, `longitude` |
| `/ioarrdata/sensor/api/ingest/wildfi/sensor/` | `payload` (JSON) |

Beide routes vereisen `device_id` en een `timestamp` in ISO 8601. Gebruik `X-IOARRDATA-INGEST-TOKEN` voor de invoer. Dit token verleent geen toegang tot gebeurtenissenlijsten of metadatabeheer.

## 2. Simuleer een nieuwe poging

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

## 3. Controleer de antwoorden

```mermaid
sequenceDiagram
    participant P as Verzamelaar
    participant A as APISIX
    participant D as IoARRData
    P->>A: POST gps
    A->>D: event_id
    D-->>P: 201 duplicate=false
    P->>A: Zelfde inhoud
    A->>D: event_id
    D-->>P: 200 duplicate=true
```

Beide ID’s moeten gelijk zijn. Het hele blok opnieuw uitvoeren maakt een nieuwe ID. Vergelijk bij `403` de instellingen van client en dienst zonder het token te tonen. Gebruik voor MQTT de afzonderlijke handleiding.

[Een positie en een temperatuur publiceren](12-events.md) · [Identiteit, validatie en opslag](02-contracts.md)

---

← [Kubernetes onderzoeken zonder uitrol](15-render.md) · [IoARR](README.md) · [Workshop · Een veldstation opleveren](20-field.md) →
