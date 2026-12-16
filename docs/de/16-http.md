# GPS-Quelle per HTTP anbinden

[IoARR](README.md) · [Français](../fr/16-http.md) · [English](../en/16-http.md) · **Deutsch** · [Nederlands](../nl/16-http.md) · [Español](../es/16-http.md) · [Português](../pt/16-http.md)

**A · 10 Min.** — Ihr Gerät hat eine GPS-Position bereits dekodiert. Was passiert, wenn es die HTTP-Anfrage nach einer Zeitüberschreitung wiederholt? Prüfen Sie die Routen wie in der [ersten Übung](10-start.md). Senden Sie dann eine fiktive Position über APISIX. Der Test speichert sie auf dem lokalen GPS-Volume.

## 1. Vertrag wählen

| POST | Spezifische Felder |
| --- | --- |
| `/ioarrdata/gps/api/ingest/wildfi/gps/` | `latitude`, `longitude` |
| `/ioarrdata/sensor/api/ingest/wildfi/sensor/` | `payload` (JSON) |

Beide Routen erfordern `device_id` und `timestamp` nach ISO 8601. Verwenden Sie `X-IOARRDATA-INGEST-TOKEN` zur Eingabe. Das Token erlaubt weder Ereignislisten noch Metadatenverwaltung.

## 2. Wiederholung simulieren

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

## 3. Antworten prüfen

```mermaid
sequenceDiagram
    participant P as Erfassung
    participant A as APISIX
    participant D as IoARRData
    P->>A: POST gps
    A->>D: event_id
    D-->>P: 201 duplicate=false
    P->>A: Gleiche Daten
    A->>D: event_id
    D-->>P: 200 duplicate=true
```

Beide IDs müssen übereinstimmen. Ein neuer Durchlauf erzeugt eine neue ID. Vergleichen Sie bei `403` Client- und Dienstkonfiguration ohne Token-Ausgabe. Für MQTT gibt es eine eigene Anleitung.

[Position und Temperatur senden](12-events.md) · [Identität, Prüfung und Speicherung](02-contracts.md)

---

← [Kubernetes ohne Bereitstellung prüfen](15-render.md) · [IoARR](README.md) · [Workshop · Feldstation abnehmen](20-field.md) →
