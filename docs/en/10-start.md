# First local session

[IoARR](README.md) · [Français](../fr/10-start.md) · **English** · [Deutsch](../de/10-start.md) · [Nederlands](../nl/10-start.md) · [Español](../es/10-start.md) · [Português](../pt/10-start.md)

**A · 25 min** — By the end of this session you’ll have a reading you can look up by its identifier. Start Docker and work in a private directory. The first run may take longer while Docker downloads the images.

## 1. Check the tools

Use Bash, Python 3.12 or later and Docker Compose v2 or later. On Windows, use a WSL Linux terminal with Docker access. Shell scripts require LF line endings.

```bash
git --version
docker version
docker compose version
python --version
openssl version
make --version
```

If you already have the repository, start at its root and skip cloning. Record the commit ID in your notebook.

```bash
git clone https://github.com/Smartappli/IoARR.git
cd IoARR
git rev-parse --short HEAD
```

Create a virtual environment for the validator. If your system uses `python3`, use that name for the first command.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install PyYAML
python -c 'import yaml; print(yaml.__version__)'
```

## 2. Start the services

`bootstrap` generates secrets with OpenSSL and refuses to overwrite `.env`. Review any existing file before sourcing it in Bash. Keep it out of Git. If 8080 is busy, change `IOARR_HTTP_PORT` before `make up`.

```bash
test -f .env || make bootstrap
make config
make validate
make up
make ps
```

## 3. Confirm the result

```bash
set -a
source .env
set +a
base="http://127.0.0.1:${IOARR_HTTP_PORT}"
python scripts/check-architecture.py --health-only
curl -fsS "$base/ioarriot/healthz"
```

Open `http://127.0.0.1:8080/` with your chosen port. Reload the page with the browser Network panel open. Module requests should use the same origin. A visible page alone cannot prove that readings arrive.

```bash
make smoke
```

Wait for `IoARR end-to-end smoke test passed`. Save the `ioarr-smoke-…` identifier. On failure record the first failing step and the affected service’s latest log lines.

```bash
docker compose ps --all
docker compose logs --tail 60 apisix apisix-bootstrap
docker compose logs --tail 60 mqtt-kafka-bridge
```

Keep the stack running for the next two lessons. When finished, this command preserves volumes.

```bash
make down
```

[Register a device without losing an edit](11-registry.md) · [Publish a location and a temperature](12-events.md) · [Troubleshoot by symptom](42-troubleshooting.md)

---

← [Use the operator console](06-interface.md) · [IoARR](README.md) · [Register a device without losing an edit](11-registry.md) →
