# Integrar uma fonte GPS por HTTP

[ArchiDEAL](README.md) · [Français](../fr/16-http.md) · [English](../en/16-http.md) · [Deutsch](../de/16-http.md) · [Nederlands](../nl/16-http.md) · [Español](../es/16-http.md) · **Português**

**A · 10 min** — Um coletor já dispõe de posições descodificadas. Envie uma ao DEALData via APISIX. O teste grava uma posição fictícia no volume GPS local. Verifique antes as rotas como na primeira sessão.

## 1. Escolha o contrato

| POST | Campos específicos |
| --- | --- |
| `/dealdata/gps/api/ingest/wildfi/gps/` | `latitude`, `longitude` |
| `/dealdata/sensor/api/ingest/wildfi/sensor/` | `payload` (JSON) |

Ambas as rotas exigem `device_id` e `timestamp` em ISO 8601. Use o cabeçalho `X-DEALDATA-INGEST-TOKEN` para ingestão. O token não permite listar eventos nem gerir metadados.

## 2. Simule uma nova tentativa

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

## 3. Verifique as respostas

```mermaid
sequenceDiagram
    participant P as Coletor
    participant A as APISIX
    participant D as DEALData
    P->>A: POST gps
    A->>D: event_id
    D-->>P: 201 duplicate=false
    P->>A: Mesmo conteúdo
    A->>D: event_id
    D-->>P: 200 duplicate=true
```

Os identificadores devem coincidir. Executar novamente todo o bloco cria outro identificador. Com `403` compare cliente e serviço sem mostrar o token. Use o tutorial separado para testar MQTT.

[Publicar uma posição e uma temperatura](12-events.md) · [Identidade, validação e persistência](02-contracts.md)

---

← [Inspecionar o Kubernetes sem implementar](15-render.md) · [ArchiDEAL](README.md) · [Workshop · Validar uma estação de campo](20-field.md) →
