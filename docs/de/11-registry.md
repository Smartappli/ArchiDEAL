# Gerät ohne Änderungsverlust registrieren

[IoARR](README.md) · [Français](../fr/11-registry.md) · [English](../en/11-registry.md) · **Deutsch** · [Nederlands](../nl/11-registry.md) · [Español](../es/11-registry.md) · [Português](../pt/11-registry.md)

**A · 15 Min.** — Sie öffnen den Eintrag von B17, um die Station umzubenennen. Während Sie tippen, aktiviert eine Kollegin die Station. Was passiert beim Speichern? Spielen Sie beide Rollen im selben Terminal durch und halten Sie die ursprüngliche Revision bereit.

```mermaid
sequenceDiagram
    participant A as Person A
    participant R as Register
    participant B as Person B
    A->>R: POST B17
    R-->>A: 201 ETag "1"
    B->>R: GET B17
    R-->>B: 200 ETag "1"
    A->>R: PATCH If-Match "1"
    R-->>A: 200 ETag "2"
    B->>R: PATCH If-Match "1"
    R-->>B: 412 device_revision_conflict
```

## 1. Testeintrag anlegen

```bash
set -a
source .env
set +a
base="http://127.0.0.1:$IOARR_HTTP_PORT"
collection="$base/ioarriot/api/devices"
id="b17-reg-$(date +%s)"
url="$collection/$id"
body=$(printf '{"device_id":"%s","display_name":"B17","kind":"sensor","status":"provisioning","labels":{"purpose":"lab"}}' "$id")
curl -si -H 'Content-Type: application/json' -d "$body" "$collection"
```

Prüfen Sie `201`, das Feld `revision` und den Header `ETag`. Behalten Sie die Anführungszeichen. Ist die Kennung vergeben, beginnen Sie mit einem neuen Testgerät.

## 2. Konflikt auslösen und lösen

```bash
update_lab() {
  curl -si -X PATCH -H 'Content-Type: application/json' \
    -H "If-Match: $1" -d "$2" "$url"
}
update_lab '"1"' '{"status":"active"}'
update_lab '"1"' '{"display_name":"B18"}'
curl -si "$url"
```

Der zweite Schreibzugriff muss `412` liefern. Der Name bleibt B17, der Status ist `active`. Lesen Sie den Datensatz erneut und vergleichen Sie die Änderungen. Verzichten Sie hier auf die Umbenennung.

## 3. Teststation stilllegen

```bash
curl -si -X DELETE -H 'If-Match: "2"' "$url"
curl -si "$url"
```

Erwarten Sie `204` und die dritte Revision, beim nächsten Lesen `404`. Die Repository-Prüfung wiederholt den Ablauf mit einer neuen Kennung.

```bash
set -a
source .env
set +a
device="lab-reg-$(date +%s)"
python scripts/check-device-registry.py --device-id "$device"
```

---

← [Erster lokaler Start](10-start.md) · [IoARR](README.md) · [Position und Temperatur senden](12-events.md) →
