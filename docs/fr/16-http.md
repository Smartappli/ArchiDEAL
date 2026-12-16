# Intégrer une source GPS par HTTP

[IoARR](README.md) · **Français** · [English](../en/16-http.md) · [Deutsch](../de/16-http.md) · [Nederlands](../nl/16-http.md) · [Español](../es/16-http.md) · [Português](../pt/16-http.md)

**A · 10 min** — Votre collecteur a déjà décodé une position GPS. Que se passe-t-il s’il renvoie la requête HTTP après un délai d’attente ? Vérifiez les routes comme lors de la [première séance](10-start.md), puis envoyez une position fictive via APISIX. Le test l’enregistre sur le volume GPS local.

## 1. Choisir le contrat

| POST | Champs spécifiques |
| --- | --- |
| `/ioarrdata/gps/api/ingest/wildfi/gps/` | `latitude`, `longitude` |
| `/ioarrdata/sensor/api/ingest/wildfi/sensor/` | `payload` (JSON) |

Les deux routes exigent `device_id` et un `timestamp` ISO 8601. Utilisez l’en-tête `X-IOARRDATA-INGEST-TOKEN` pour l’ingestion. Ce jeton n’autorise ni la consultation de la collection ni l’administration des métadonnées.

## 2. Simuler une nouvelle tentative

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

## 3. Contrôler les réponses

```mermaid
sequenceDiagram
    participant P as Collecteur
    participant A as APISIX
    participant D as IoARRData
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

← [Examiner Kubernetes sans rien déployer](15-render.md) · [IoARR](README.md) · [Atelier · Réception d’une station de terrain](20-field.md) →
