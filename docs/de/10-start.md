# Erster lokaler Start

[IoARR](README.md) · [Français](../fr/10-start.md) · [English](../en/10-start.md) · **Deutsch** · [Nederlands](../nl/10-start.md) · [Español](../es/10-start.md) · [Português](../pt/10-start.md)

**A · 25 Min.** — Am Ende dieser Übung können Sie eine Messung anhand ihrer Kennung wiederfinden. Starten Sie Docker und arbeiten Sie in einem privaten Verzeichnis. Planen Sie beim ersten Start etwas mehr Zeit für den Download der Images ein.

## 1. Werkzeuge prüfen

Verwenden Sie Bash, Python ab 3.12 und Docker Compose ab v2. Nutzen Sie unter Windows ein WSL-Linux-Terminal mit Docker-Zugriff. Shellskripte benötigen LF-Zeilenenden.

```bash
git --version
docker version
docker compose version
python --version
openssl version
make --version
```

Wenn das Repository schon vorliegt, wechseln Sie direkt ins Stammverzeichnis. Notieren Sie die Commit-ID.

```bash
git clone https://github.com/Smartappli/IoARR.git
cd IoARR
git rev-parse --short HEAD
```

Erstellen Sie eine virtuelle Umgebung für die Prüfung. Nutzen Sie beim ersten Befehl gegebenenfalls `python3`.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install PyYAML
python -c 'import yaml; print(yaml.__version__)'
```

## 2. Dienste starten

`bootstrap` erzeugt Geheimnisse mit OpenSSL und überschreibt keine `.env`. Prüfen Sie vorhandene Dateien vor dem Einlesen in Bash. Halten Sie sie aus Git heraus. Bei belegtem Port 8080 ändern Sie `IOARR_HTTP_PORT` vor `make up`.

```bash
test -f .env || make bootstrap
make config
make validate
make up
make ps
```

## 3. Ergebnis prüfen

```bash
set -a
source .env
set +a
base="http://127.0.0.1:${IOARR_HTTP_PORT}"
python scripts/check-architecture.py --health-only
curl -fsS "$base/ioarriot/healthz"
```

Öffnen Sie `http://127.0.0.1:8080/` mit dem gewählten Port. Laden Sie die Seite bei geöffnetem Netzwerk-Tab neu. Modulaufrufe sollen denselben Ursprung verwenden. Eine sichtbare Seite allein belegt den Messwerteingang noch nicht.

```bash
make smoke
```

Warten Sie auf `IoARR end-to-end smoke test passed`. Notieren Sie die Kennung `ioarr-smoke-…`. Bei Fehlern erfassen Sie den ersten fehlgeschlagenen Schritt und die letzten Logzeilen des Dienstes.

```bash
docker compose ps --all
docker compose logs --tail 60 apisix apisix-bootstrap
docker compose logs --tail 60 mqtt-kafka-bridge
```

Lassen Sie die Umgebung für die nächsten beiden Lektionen laufen. Zum Abschluss erhält dieser Befehl die Volumes.

```bash
make down
```

[Gerät ohne Änderungsverlust registrieren](11-registry.md) · [Position und Temperatur senden](12-events.md) · [Fehlersuche nach Symptom](42-troubleshooting.md)

---

← [Bedienkonsole verwenden](06-interface.md) · [IoARR](README.md) · [Gerät ohne Änderungsverlust registrieren](11-registry.md) →
