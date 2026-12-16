# Position und Temperatur senden

[IoARR](README.md) · [Français](../fr/12-events.md) · [English](../en/12-events.md) · **Deutsch** · [Nederlands](../nl/12-events.md) · [Español](../es/12-events.md) · [Português](../pt/12-events.md)

**A · 20 Min.** — Senden Sie eine GPS-Position und eine Temperatur. Senden Sie danach dieselbe Position noch einmal und prüfen Sie über beide APIs, was gespeichert wurde.

Starten Sie die kompakte Umgebung auf einem privaten Testrechner. Prüfen Sie `.env` vor dem Laden. Der MQTT-Client verwendet das Demopasswort. Lassen Sie die Bash-Ablaufverfolgung (`set -x`) ausgeschaltet.

## 1. Zwei getrennte Ereignisse erzeugen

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

Beide Nachrichten betreffen dasselbe Gerät zur selben UTC-Zeit. Die Endungen `-g` und `-t` unterscheiden ihre Kennungen. Der temporäre Container erreicht VerneMQ über das private Netz `ingest`.

```mermaid
flowchart TD
  D["Station B17"] --> G["devices/B17/gps"]
  D --> T["devices/B17/sensor"]
  G --> K[raw.gps] --> P[(GPS)]
  T --> S[raw.sensor] --> Q[(Sensor)]
  G -.-> R["Identische Wiederholung"]
  R -.-> K
```

## 2. Beide Abrufe prüfen

```bash
check_lab() {
  docker compose exec -T "ioarrdata-$1" python - \
    --compose-event-layer "$1" --device-id "$id" < scripts/check-architecture.py
}
check_lab gps
check_lab sensor
```

Suchen Sie im selben Terminal `ok: persisted gps event` und `ok: persisted sensor event` mit derselben Kennung. Das Skript prüft die Ablehnung anonymer Anfragen, liest jede API über APISIX und entfernt die temporäre lokale Sitzung.

## 3. Mit derselben Kennung wiederholen

```bash
publish_lab gps "$gps"
check_lab gps
```

Lassen Sie `id`, `stamp` und `gps` unverändert. Die Prüfung erwartet eine Position. Schritt eins würde eine neue Station erzeugen und den Vergleich ungültig machen.

[Identität, Prüfung und Speicherung](02-contracts.md) · [Workshop · Feldstation abnehmen](20-field.md) · [Übung 1 · Wie viele Messwerte?](30-replay.md)

---

← [Gerät ohne Änderungsverlust registrieren](11-registry.md) · [IoARR](README.md) · [Frühere Objektversion abrufen](13-rustfs.md) →
