# Intégrer une source GPS par HTTP

[ArchiDEAL](README.md) · **Français** · [English](../en/16-http.md) · [Deutsch](../de/16-http.md) · [Nederlands](../nl/16-http.md) · [Español](../es/16-http.md) · [Português](../pt/16-http.md)

**A · 10 min** — Un collecteur possède déjà des positions décodées. Envoyez-en une à DEALData via APISIX. Le test écrit une position fictive dans le volume GPS local. Vérifiez la disponibilité des routes avec la première visite avant de commencer.

## 1. Choisir le contrat

| POST | Champs spécifiques |
| --- | --- |
| `/dealdata/gps/api/ingest/wildfi/gps/` | `latitude`, `longitude` |
| `/dealdata/sensor/api/ingest/wildfi/sensor/` | `payload` (JSON) |

Les deux routes exigent `device_id` et un `timestamp` ISO 8601. Utilisez l’en-tête `X-DEALDATA-INGEST-TOKEN` pour l’ingestion. Ce jeton n’autorise ni la consultation de la collection ni l’administration des métadonnées.

## 2. Simuler une nouvelle tentative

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

## 3. Contrôler les réponses

```mermaid
sequenceDiagram
    participant P as Collecteur
    participant A as APISIX
    participant D as DEALData
    P->>A: POST gps
    A->>D: event_id
    D-->>P: 201 duplicate=false
    P->>A: Même contenu
    A->>D: event_id
    D-->>P: 200 duplicate=true
```

Les identifiants doivent être identiques. Une nouvelle exécution complète produit un nouvel identifiant. Si la réponse est `403`, comparez la configuration du client et du service sans afficher le jeton. Pour tester MQTT, utilisez le tutoriel de publication séparé.

[Publier une position et une température](12-events.md) · [Identité, validation et persistance](02-contracts.md)

---

← [Examiner Kubernetes sans rien déployer](15-render.md) · [ArchiDEAL](README.md) · [Atelier · Réception d’une station de terrain](20-field.md) →
