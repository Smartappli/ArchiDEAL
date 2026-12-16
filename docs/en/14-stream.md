# Trace a Flink job to storage

[IoARR](README.md) · [Français](../fr/14-stream.md) · **English** · [Deutsch](../de/14-stream.md) · [Nederlands](../nl/14-stream.md) · [Español](../es/14-stream.md) · [Português](../pt/14-stream.md)

**B · 35 min** — Watch Flink write a checkpoint to RustFS while it processes readings. Run the test in one terminal and inspect the job in a second one before the test stops it.

Stop the compact stack first. Use a trusted workstation with a recent Docker Compose, Python and GNU `timeout`. Keep the development ports private.

## 1. Prepare local values

In a fresh checkout the block creates `components/IoARRIoT/.env` without overwriting an existing file. If it exists, review the variables in `.env.example` and run only the Compose validation. This configuration covers the focused test path.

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

## 2. Observe the flow

```bash
bash scripts/smoke-e2e.sh
```

```mermaid
flowchart LR
  D[MQTT] --> B[IoARRIoT]
  B --> V{"Valid contract?"}
  V --> K[raw.sensor] --> F[Flink 2.2.2]
  V --> L[dlq.events]
  F --> E[features.events]
  F --> S[state.latest]
  F --> R["RustFS checkpoints"]
```

Copy the `JobID` after both TaskManagers register. Query the running job in the second terminal. The test cancels it on exit.

```bash
curl -fsS http://127.0.0.1:8081/jobs
read -r -p "JobID > " job
curl -fsS "http://127.0.0.1:8081/jobs/$job/checkpoints" | python -m json.tool
```

## 3. Interpret the result

- `counts.completed` grows and `latest.completed.external_path` starts with `s3://flink-checkpoints/streaming/`. An early attempt can fail during startup. Check logs for repeated failures.
- The incomplete camera event should reach `dlq.events`. For the sensor compare `event_id` in `raw.sensor` with `source_event_id` in the outputs. Wait for `E2E smoke test passed`.

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml logs --tail 60 \
  flink-jobmanager flink-taskmanager-1 flink-taskmanager-2 rustfs-init
```

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml down
```

---

← [Retrieve an earlier object version](13-rustfs.md) · [IoARR](README.md) · [Inspect Kubernetes without deploying](15-render.md) →
