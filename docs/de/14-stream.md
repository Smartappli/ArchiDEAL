# Einen Flink-Job bis zum Speicher verfolgen

[IoARR](README.md) · [Français](../fr/14-stream.md) · [English](../en/14-stream.md) · **Deutsch** · [Nederlands](../nl/14-stream.md) · [Español](../es/14-stream.md) · [Português](../pt/14-stream.md)

**B · 35 Min.** — Verfolgen Sie, wie Flink während der Verarbeitung einen Checkpoint in RustFS speichert. Starten Sie den Test in einem Terminal und prüfen Sie den Job in einem zweiten, bevor der Test ihn beendet.

Stoppen Sie zuerst die kompakte Umgebung. Verwenden Sie einen vertrauenswürdigen Rechner mit einer aktuellen Version von Docker Compose, Python und GNU `timeout`. Halten Sie die Entwicklungsports privat.

## 1. Lokale Werte vorbereiten

In einer neuen Arbeitskopie erzeugt der Block `components/IoARRIoT/.env` ohne vorhandene Dateien zu überschreiben. Bei vorhandener Datei prüfen Sie die Variablen in `.env.example` und führen nur die Compose-Prüfung aus. Diese Konfiguration deckt den Testpfad ab.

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

## 2. Datenfluss beobachten

```bash
bash scripts/smoke-e2e.sh
```

```mermaid
flowchart LR
  D[MQTT] --> B[IoARRIoT]
  B --> V{"Vertrag erfüllt?"}
  V --> K[raw.sensor] --> F[Flink 2.2.2]
  V --> L[dlq.events]
  F --> E[features.events]
  F --> S[state.latest]
  F --> R["RustFS-Prüfpunkte"]
```

Kopieren Sie die `JobID` nach der Registrierung beider TaskManager. Fragen Sie den laufenden Job im zweiten Terminal ab. Am Ende bricht der Test den Job ab.

```bash
curl -fsS http://127.0.0.1:8081/jobs
read -r -p "JobID > " job
curl -fsS "http://127.0.0.1:8081/jobs/$job/checkpoints" | python -m json.tool
```

## 3. Ergebnis einordnen

- `counts.completed` steigt und `latest.completed.external_path` beginnt mit `s3://flink-checkpoints/streaming/`. Ein erster Versuch kann beim Start scheitern. Bei wiederholten Fehlern prüfen Sie die Logs.
- Das unvollständige Kameraereignis gehört nach `dlq.events`. Vergleichen Sie `event_id` aus `raw.sensor` mit `source_event_id` der Ausgaben. Warten Sie auf `E2E smoke test passed`.

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml logs --tail 60 \
  flink-jobmanager flink-taskmanager-1 flink-taskmanager-2 rustfs-init
```

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml down
```

---

← [Frühere Objektversion abrufen](13-rustfs.md) · [IoARR](README.md) · [Kubernetes ohne Bereitstellung prüfen](15-render.md) →
