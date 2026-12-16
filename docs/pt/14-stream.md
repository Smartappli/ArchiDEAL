# Acompanhar uma tarefa Flink até ao armazenamento

[IoARR](README.md) · [Français](../fr/14-stream.md) · [English](../en/14-stream.md) · [Deutsch](../de/14-stream.md) · [Nederlands](../nl/14-stream.md) · [Español](../es/14-stream.md) · **Português**

**B · 35 min** — Veja como o Flink guarda um ponto de controlo no RustFS enquanto processa as medições. Inicie o teste num terminal e observe a tarefa noutro antes de o teste a terminar.

Pare primeiro o ambiente compacto. Use um computador de confiança com uma versão recente do Docker Compose, Python e GNU `timeout`. Mantenha os portos de desenvolvimento na rede privada.

## 1. Prepare os valores locais

Numa cópia nova o bloco cria `components/IoARRIoT/.env` sem substituir um ficheiro existente. Se já existir, reveja as variáveis de `.env.example` e execute apenas a validação do Compose. Esta configuração cobre o percurso de teste.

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

## 2. Observe o fluxo

```bash
bash scripts/smoke-e2e.sh
```

```mermaid
flowchart LR
  D[MQTT] --> B[IoARRIoT]
  B --> V{"Contrato válido?"}
  V --> K[raw.sensor] --> F[Flink 2.2.2]
  V --> L[dlq.events]
  F --> E[features.events]
  F --> S[state.latest]
  F --> R["Pontos de controlo RustFS"]
```

Copie o `JobID` após o registo dos dois TaskManagers. Consulte a tarefa no segundo terminal durante a execução. O teste cancela-a no final.

```bash
curl -fsS http://127.0.0.1:8081/jobs
read -r -p "JobID > " job
curl -fsS "http://127.0.0.1:8081/jobs/$job/checkpoints" | python -m json.tool
```

## 3. Interprete o resultado

- `counts.completed` aumenta e `latest.completed.external_path` começa por `s3://flink-checkpoints/streaming/`. A primeira tentativa pode falhar no arranque. Se voltar a acontecer, consulte os registos.
- O evento incompleto da câmara deve chegar a `dlq.events`. Compare `event_id` de `raw.sensor` com `source_event_id` das saídas. Aguarde `E2E smoke test passed`.

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml logs --tail 60 \
  flink-jobmanager flink-taskmanager-1 flink-taskmanager-2 rustfs-init
```

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml down
```

---

← [Recuperar uma versão anterior de um objeto](13-rustfs.md) · [IoARR](README.md) · [Inspecionar o Kubernetes sem implementar](15-render.md) →
