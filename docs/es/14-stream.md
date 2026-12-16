# Seguir un trabajo de Flink hasta el almacenamiento

[IoARR](README.md) · [Français](../fr/14-stream.md) · [English](../en/14-stream.md) · [Deutsch](../de/14-stream.md) · [Nederlands](../nl/14-stream.md) · **Español** · [Português](../pt/14-stream.md)

**B · 35 min** — Observa cómo Flink guarda un punto de control en RustFS mientras procesa las mediciones. Inicia la prueba en una terminal y examina la tarea en otra antes de que la prueba la detenga.

Detén primero el entorno compacto. Usa un equipo de confianza con una versión reciente de Docker Compose, Python y GNU `timeout`. Mantén los puertos de desarrollo en la red privada.

## 1. Prepara los valores locales

En una copia nueva el bloque crea `components/IoARRIoT/.env` sin sobrescribir un archivo existente. Si ya existe, revisa las variables de `.env.example` y ejecuta solo la validación de Compose. La configuración cubre esta prueba específica.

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

## 2. Observa el flujo

```bash
bash scripts/smoke-e2e.sh
```

```mermaid
flowchart LR
  D[MQTT] --> B[IoARRIoT]
  B --> V{"¿Contrato válido?"}
  V --> K[raw.sensor] --> F[Flink 2.2.2]
  V --> L[dlq.events]
  F --> E[features.events]
  F --> S[state.latest]
  F --> R["Puntos de control RustFS"]
```

Copia el `JobID` cuando se registren los dos TaskManagers. Consulta el trabajo en la segunda terminal mientras se ejecuta. La prueba lo cancela al terminar.

```bash
curl -fsS http://127.0.0.1:8081/jobs
read -r -p "JobID > " job
curl -fsS "http://127.0.0.1:8081/jobs/$job/checkpoints" | python -m json.tool
```

## 3. Interpreta el resultado

- `counts.completed` aumenta y `latest.completed.external_path` empieza por `s3://flink-checkpoints/streaming/`. Puede fallar el primer intento durante el arranque. Si se repite, revisa los registros.
- El evento incompleto de cámara debe llegar a `dlq.events`. Compara `event_id` de `raw.sensor` con `source_event_id` de las salidas. Espera `E2E smoke test passed`.

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml logs --tail 60 \
  flink-jobmanager flink-taskmanager-1 flink-taskmanager-2 rustfs-init
```

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml down
```

---

← [Recuperar una versión anterior de un objeto](13-rustfs.md) · [IoARR](README.md) · [Inspeccionar Kubernetes sin desplegar](15-render.md) →
