# Een positie en een temperatuur publiceren

[IoARR](README.md) · [Français](../fr/12-events.md) · [English](../en/12-events.md) · [Deutsch](../de/12-events.md) · **Nederlands** · [Español](../es/12-events.md) · [Português](../pt/12-events.md)

**A · 20 min** — Verstuur een gps-positie en een temperatuur en stuur dezelfde positie nog eens door. Kijk via beide API’s wat er is opgeslagen.

Start de compacte omgeving op een afgeschermde testcomputer. Controleer `.env` voordat u het bestand laadt. De MQTT-client gebruikt het demowachtwoord. Laat daarom de traceerfunctie van Bash (`set -x`) uitgeschakeld.

## 1. Maak twee afzonderlijke gebeurtenissen

```bash
set -a
source .env
set +a
id="b17-$(date +%s)"
stamp=$(date -u +%Y-%m-%dT%H:%M:%SZ)
gps=$(printf '{"message_id":"%s-g","timestamp":"%s","latitude":50.8503,"longitude":4.3517}' "$id" "$stamp")
sensor=$(printf '{"message_id":"%s-t","timestamp":"%s","sensor_type":"temperature","value":21.5,"unit":"celsius"}' "$id" "$stamp")
publish_lab() {
  docker compose --profile tools run --rm --no-deps -T mqtt-client \
    -h vernemq -p 1883 -u admin -P "$VERNEMQ_ADMIN_PASSWORD" \
    -q 1 -t "devices/$id/$1" -m "$2"
}
publish_lab gps "$gps"
publish_lab sensor "$sensor"
```

Beide berichten delen een apparaat en een UTC-tijdstip. De achtervoegsels `-g` en `-t` onderscheiden hun ID’s. De tijdelijke container bereikt VerneMQ via het privénetwerk `ingest`.

```mermaid
flowchart TD
  D["Station B17"] --> G["devices/B17/gps"]
  D --> T["devices/B17/sensor"]
  G --> K[raw.gps] --> P[(GPS)]
  T --> S[raw.sensor] --> Q[(Sensor)]
  G -.-> R["Identieke herhaling"]
  R -.-> K
```

## 2. Controleer beide resultaten

```bash
check_lab() {
  docker compose exec -T "ioarrdata-$1" python - \
    --compose-event-layer "$1" --device-id "$id" < scripts/check-architecture.py
}
check_lab gps
check_lab sensor
```

Zoek in dezelfde terminal `ok: persisted gps event` en `ok: persisted sensor event` met dezelfde ID. Het script controleert de weigering van anonieme toegang, leest elke API via APISIX en verwijdert daarna de tijdelijke lokale sessie.

## 3. Herhaal met dezelfde identiteit

```bash
publish_lab gps "$gps"
check_lab gps
```

Laat `id`, `stamp` en `gps` ongewijzigd. De controle verwacht één positie. Als u stap één herhaalt, maakt u een nieuw station en vervalt de vergelijking.

[Identiteit, validatie en opslag](02-contracts.md) · [Workshop · Een veldstation opleveren](20-field.md) · [Practicum 1 · Hoeveel metingen?](30-replay.md)

---

← [Een apparaat registreren zonder wijzigingen te verliezen](11-registry.md) · [IoARR](README.md) · [Een eerdere objectversie terughalen](13-rustfs.md) →
