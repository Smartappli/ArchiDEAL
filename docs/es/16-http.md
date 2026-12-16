# Integrar una fuente GPS por HTTP

[ArchiDEAL](README.md) · [Français](../fr/16-http.md) · [English](../en/16-http.md) · [Deutsch](../de/16-http.md) · [Nederlands](../nl/16-http.md) · **Español** · [Português](../pt/16-http.md)

**A · 10 min** — Un colector dispone de posiciones decodificadas. Envía una a DEALData mediante APISIX. La prueba guarda una posición ficticia en el volumen GPS local. Comprueba antes las rutas según la primera sesión.

## 1. Elige el contrato

| POST | Campos específicos |
| --- | --- |
| `/dealdata/gps/api/ingest/wildfi/gps/` | `latitude`, `longitude` |
| `/dealdata/sensor/api/ingest/wildfi/sensor/` | `payload` (JSON) |

Ambas rutas requieren `device_id` y `timestamp` ISO 8601. Usa la cabecera `X-DEALDATA-INGEST-TOKEN` para la ingesta. El token no autoriza listar eventos ni administrar metadatos.

## 2. Simula un reintento

```bash
set -a
source .env
set +a
python - <<'PY'
from datetime import datetime, timezone
import json, os, uuid
from urllib.request import Request, urlopen

url = ("http://127.0.0.1:" + os.environ["ARCHIDEAL_HTTP_PORT"]
       + "/dealdata/gps/api/ingest/wildfi/gps/")
uid = uuid.uuid4().hex
device = "lab-" + uid
payload = {
    "device_id": device, "source": "archideal-lab", "event_id": "gps-" + uid,
    "timestamp": datetime.now(timezone.utc).isoformat(),
    "mqtt_topic": f"wildfi/{device}/gps",
    "latitude": 50.6333, "longitude": 5.5667, "payload": {"fix": 3},
}
headers = {"Content-Type": "application/json",
           "X-DEALDATA-INGEST-TOKEN": os.environ["DEALDATA_INGEST_TOKEN"]}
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

## 3. Comprueba las respuestas

```mermaid
sequenceDiagram
    participant P as Colector
    participant A as APISIX
    participant D as DEALData
    P->>A: POST gps
    A->>D: event_id
    D-->>P: 201 duplicate=false
    P->>A: Mismo contenido
    A->>D: event_id
    D-->>P: 200 duplicate=true
```

Ambos identificadores deben coincidir. Ejecutar el bloque completo crea otro identificador. Ante un `403` compara cliente y servicio sin mostrar el token. Usa el tutorial independiente para probar MQTT.

[Publicar una posición y una temperatura](12-events.md) · [Identidad, validación y persistencia](02-contracts.md)

---

← [Inspeccionar Kubernetes sin desplegar](15-render.md) · [ArchiDEAL](README.md) · [Taller · Validar una estación de campo](20-field.md) →
