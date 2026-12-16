# Eerste lokale sessie

[IoARR](README.md) · [Français](../fr/10-start.md) · [English](../en/10-start.md) · [Deutsch](../de/10-start.md) · **Nederlands** · [Español](../es/10-start.md) · [Português](../pt/10-start.md)

**A · 25 min** — Na deze oefening kunt u een meting terugvinden aan de hand van de identificatiecode. Start Docker en werk in een map waartoe alleen u toegang hebt. Reken de eerste keer wat extra tijd voor het downloaden van de images.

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
git clone https://github.com/Smartappli/IoARR.git
cd IoARR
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

`bootstrap` genereert geheimen met OpenSSL en overschrijft `.env` niet. Controleer een bestaand bestand voordat u het in Bash laadt. Houd het buiten Git. Wijzig bij een bezette poort 8080 eerst `IOARR_HTTP_PORT` en voer dan `make up` uit.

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
base="http://127.0.0.1:${IOARR_HTTP_PORT}"
python scripts/check-architecture.py --health-only
curl -fsS "$base/ioarriot/healthz"
```

Open `http://127.0.0.1:8080/` met de gekozen poort. Herlaad de pagina met het netwerkpaneel open. Moduleaanroepen moeten dezelfde oorsprong gebruiken. Een zichtbare pagina bewijst nog niet dat metingen aankomen.

```bash
make smoke
```

Wacht op `IoARR end-to-end smoke test passed`. Noteer de identificatie `ioarr-smoke-…`. Noteer bij problemen de eerste mislukte stap en de laatste logregels van de dienst.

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

← [De beheerconsole gebruiken](06-interface.md) · [IoARR](README.md) · [Een apparaat registreren zonder wijzigingen te verliezen](11-registry.md) →
