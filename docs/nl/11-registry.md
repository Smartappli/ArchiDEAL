# Een apparaat registreren zonder wijzigingen te verliezen

[ArchiDEAL](README.md) · [Français](../fr/11-registry.md) · [English](../en/11-registry.md) · [Deutsch](../de/11-registry.md) · **Nederlands** · [Español](../es/11-registry.md) · [Português](../pt/11-registry.md)

**A · 15 min** — Twee mensen openen B17. De ene activeert het apparaat. De andere probeert de naam via het oude formulier te wijzigen. Gebruik steeds dezelfde terminal.

```mermaid
sequenceDiagram
    participant A as Beheerder A
    participant R as Register
    participant B as Beheerder B
    A->>R: POST B17
    R-->>A: 201 ETag "1"
    B->>R: GET B17
    R-->>B: 200 ETag "1"
    A->>R: PATCH If-Match "1"
    R-->>A: 200 ETag "2"
    B->>R: PATCH If-Match "1"
    R-->>B: 412 device_revision_conflict
```

## 1. Maak een testrecord

```bash
set -a
source .env
set +a
base="http://127.0.0.1:$ARCHIDEAL_HTTP_PORT"
collection="$base/dealiot/api/devices"
id="b17-reg-$(date +%s)"
url="$collection/$id"
body=$(printf '{"device_id":"%s","display_name":"B17","kind":"sensor","status":"provisioning","labels":{"purpose":"lab"}}' "$id")
curl -si -H 'Content-Type: application/json' -d "$body" "$collection"
```

Controleer `201`, het veld `revision` en de header `ETag`. Behoud de aanhalingstekens. Kies een nieuwe test-ID als de ID al bestaat.

## 2. Veroorzaak het conflict en los het op

```bash
update_lab() {
  curl -si -X PATCH -H 'Content-Type: application/json' \
    -H "If-Match: $1" -d "$2" "$url"
}
update_lab '"1"' '{"status":"active"}'
update_lab '"1"' '{"display_name":"B18"}'
curl -si "$url"
```

De tweede schrijfactie moet `412` geven. De naam blijft B17 en de status is `active`. Lees het record opnieuw en vergelijk de wijzigingen. Laat de naamswijziging hier vervallen.

## 3. Neem het teststation uit gebruik

```bash
curl -si -X DELETE -H 'If-Match: "2"' "$url"
curl -si "$url"
```

Verwacht `204` en een derde revisie, gevolgd door `404` bij het lezen. Herhaal de cyclus met een nieuwe ID via de repositorycontrole.

```bash
set -a
source .env
set +a
device="lab-reg-$(date +%s)"
python scripts/check-device-registry.py --device-id "$device"
```

---

← [Eerste lokale sessie](10-start.md) · [ArchiDEAL](README.md) · [Een positie en een temperatuur publiceren](12-events.md) →
