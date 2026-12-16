# Eerste lokale sessie

[ArchiDEAL](README.md) · [Français](../fr/10-start.md) · [English](../en/10-start.md) · [Deutsch](../de/10-start.md) · **Nederlands** · [Español](../es/10-start.md) · [Português](../pt/10-start.md)

**A · 25 min** — Open de interface en toon aan dat een fictieve meting is opgeslagen. Werk in een privémap met een actieve Docker-engine.

## 1. Controleer de hulpmiddelen

Gebruik Bash, Python 3.12 of hoger en Docker Compose v2 of hoger. Gebruik op Windows een Linux-terminal in WSL met toegang tot Docker. Shellscripts vereisen LF-regeleinden.

```bash
git --version
docker version
docker compose version
python --version
openssl version
make --version
```

Hebt u de repository al, ga dan naar de hoofdmap en sla het klonen over. Noteer de commit-ID.

```bash
git clone https://github.com/Smartappli/ArchiDEAL.git
cd ArchiDEAL
git rev-parse --short HEAD
```

Maak een virtuele omgeving voor de controle. Gebruik voor de eerste opdracht zo nodig `python3`.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install PyYAML
python -c 'import yaml; print(yaml.__version__)'
```

## 2. Start de diensten

`bootstrap` genereert geheimen met OpenSSL en overschrijft `.env` niet. Controleer een bestaand bestand voordat u het in Bash laadt. Houd het buiten Git. Wijzig bij een bezette poort 8080 eerst `ARCHIDEAL_HTTP_PORT` en voer dan `make up` uit.

```bash
test -f .env || make bootstrap
make config
make validate
make up
make ps
```

## 3. Bevestig het resultaat

```bash
set -a
source .env
set +a
base="http://127.0.0.1:${ARCHIDEAL_HTTP_PORT}"
python scripts/check-architecture.py --health-only
curl -fsS "$base/dealiot/healthz"
```

Open `http://127.0.0.1:8080/` met de gekozen poort. Herlaad de pagina met het netwerkpaneel open. Moduleaanroepen moeten dezelfde oorsprong gebruiken. Een zichtbare pagina bewijst nog niet dat metingen aankomen.

```bash
make smoke
```

Wacht op `ArchiDEAL end-to-end smoke test passed`. Noteer de identificatie `archideal-smoke-…`. Noteer bij problemen de eerste mislukte stap en de laatste logregels van de dienst.

```bash
docker compose ps --all
docker compose logs --tail 60 apisix apisix-bootstrap
docker compose logs --tail 60 mqtt-kafka-bridge
```

Laat de omgeving draaien voor de volgende twee lessen. Sluit af met deze opdracht die de volumes bewaart.

```bash
make down
```

[Een apparaat registreren zonder wijzigingen te verliezen](11-registry.md) · [Een positie en een temperatuur publiceren](12-events.md) · [Problemen per symptoom oplossen](42-troubleshooting.md)

---

← [De beheerconsole gebruiken](06-interface.md) · [ArchiDEAL](README.md) · [Een apparaat registreren zonder wijzigingen te verliezen](11-registry.md) →
