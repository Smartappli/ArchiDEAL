# Volg een Flink-taak tot de opslag

[IoARR](README.md) · [Français](../fr/14-stream.md) · [English](../en/14-stream.md) · [Deutsch](../de/14-stream.md) · **Nederlands** · [Español](../es/14-stream.md) · [Português](../pt/14-stream.md)

**B · 35 min** — Volg hoe Flink tijdens de verwerking een checkpoint in RustFS opslaat. Start de test in één terminalvenster en bekijk de taak in een tweede venster voordat de test de taak stopt.

Stop eerst de compacte omgeving. Gebruik een vertrouwde computer met een recente versie van Docker Compose, Python en GNU `timeout`. Scherm de ontwikkelpoorten af.

## 1. Bereid lokale waarden voor

Dit blok maakt in een nieuwe kopie `components/IoARRIoT/.env` zonder een bestaand bestand te overschrijven. Bestaat het al, controleer dan de variabelen van `.env.example` en voer alleen de Compose-controle uit. Deze configuratie volstaat voor deze test.

```bash
cd components/IoARRIoT
python - <<'PY'
import base64, os, re, secrets
from pathlib import Path
src = Path(".env.example").read_text(encoding="utf-8")
src = re.sub("<generate-random-value>", lambda _: secrets.token_hex(16), src)
fernet = base64.urlsafe_b64encode(secrets.token_bytes(32)).decode()
src = src.replace("<generate-with-airflow-fernet>", fernet)
src = src.replace("<sandbox-or-production-token>", "")
with os.fdopen(os.open(".env", os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600), "w") as f:
    f.write(src)
PY
docker compose -f docker-compose.yml -f docker-compose.dev.yml config -q
```

## 2. Bekijk de stroom

```bash
bash scripts/smoke-e2e.sh
```

```mermaid
flowchart LR
  D[MQTT] --> B[IoARRIoT]
  B --> V{"Geldig contract?"}
  V --> K[raw.sensor] --> F[Flink 2.2.2]
  V --> L[dlq.events]
  F --> E[features.events]
  F --> S[state.latest]
  F --> R["RustFS-controlepunten"]
```

Kopieer de `JobID` nadat beide TaskManagers zich hebben geregistreerd. Vraag de actieve taak op in de tweede terminal. De test annuleert de taak na afloop.

```bash
curl -fsS http://127.0.0.1:8081/jobs
read -r -p "JobID > " job
curl -fsS "http://127.0.0.1:8081/jobs/$job/checkpoints" | python -m json.tool
```

## 3. Beoordeel het resultaat

- `counts.completed` stijgt en `latest.completed.external_path` begint met `s3://flink-checkpoints/streaming/`. Een eerste poging kan tijdens het opstarten mislukken. Controleer de logs bij herhaling.
- Het onvolledige camerabericht hoort in `dlq.events`. Vergelijk `event_id` uit `raw.sensor` met `source_event_id` in de uitvoer. Wacht op `E2E smoke test passed`.

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml logs --tail 60 \
  flink-jobmanager flink-taskmanager-1 flink-taskmanager-2 rustfs-init
```

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml down
```

---

← [Een eerdere objectversie terughalen](13-rustfs.md) · [IoARR](README.md) · [Kubernetes onderzoeken zonder uitrol](15-render.md) →
