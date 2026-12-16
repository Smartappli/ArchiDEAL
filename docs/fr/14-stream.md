# Suivre un traitement Flink jusqu’au stockage

[IoARR](README.md) · **Français** · [English](../en/14-stream.md) · [Deutsch](../de/14-stream.md) · [Nederlands](../nl/14-stream.md) · [Español](../es/14-stream.md) · [Português](../pt/14-stream.md)

**B · 35 min** — Observez comment Flink enregistre un point de contrôle dans RustFS pendant le traitement des mesures. Lancez le test dans un terminal et examinez la tâche dans un second avant que le test ne l’arrête.

Arrêtez d’abord la pile compacte. Utilisez un poste de confiance avec une version récente de Docker Compose, Python et GNU `timeout`. Limitez l’accès aux ports de développement à ce poste.

## 1. Préparer les valeurs locales

Dans une copie neuve, le bloc crée `components/IoARRIoT/.env` sans écraser un fichier existant. Si le fichier existe, vérifiez les variables de `.env.example` et exécutez seulement la validation Compose. Cette configuration couvre le parcours de test ciblé.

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

## 2. Observer le flux

```bash
bash scripts/smoke-e2e.sh
```

```mermaid
flowchart LR
  D[MQTT] --> B[IoARRIoT]
  B --> V{"Contrat valide ?"}
  V --> K[raw.sensor] --> F[Flink 2.2.2]
  V --> L[dlq.events]
  F --> E[features.events]
  F --> S[state.latest]
  F --> R["Points de contrôle RustFS"]
```

Copiez le `JobID` après l’enregistrement des deux TaskManagers. Dans le second terminal, interrogez le job pendant son exécution. Le script l’annule en fin de test.

```bash
curl -fsS http://127.0.0.1:8081/jobs
read -r -p "JobID > " job
curl -fsS "http://127.0.0.1:8081/jobs/$job/checkpoints" | python -m json.tool
```

## 3. Interpréter le résultat

- `counts.completed` augmente et `latest.completed.external_path` commence par `s3://flink-checkpoints/streaming/`. Un premier échec est possible pendant le démarrage. En cas d’échecs répétés, examinez les journaux.
- L’événement caméra incomplet doit atteindre `dlq.events`. Pour le capteur, comparez `event_id` dans `raw.sensor` avec `source_event_id` dans les sorties. Attendez `E2E smoke test passed`.

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml logs --tail 60 \
  flink-jobmanager flink-taskmanager-1 flink-taskmanager-2 rustfs-init
```

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml down
```

---

← [Retrouver la version précédente d’un objet](13-rustfs.md) · [IoARR](README.md) · [Examiner Kubernetes sans rien déployer](15-render.md) →
