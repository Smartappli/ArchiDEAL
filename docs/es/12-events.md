# Publicar una posición y una temperatura

[ArchiDEAL](README.md) · [Français](../fr/12-events.md) · [English](../en/12-events.md) · [Deutsch](../de/12-events.md) · [Nederlands](../nl/12-events.md) · **Español** · [Português](../pt/12-events.md)

**A · 20 min** — Inicia el entorno compacto. Revisa `.env` antes de cargarlo. Usa un equipo privado de pruebas sin traza Bash `set -x`. El cliente MQTT local usa la contraseña de demostración.

## 1. Genera dos eventos distintos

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

Ambos mensajes comparten dispositivo y hora UTC. Los sufijos `-g` y `-t` distinguen los identificadores. El contenedor temporal llega a VerneMQ por la red privada `ingest`.

```mermaid
flowchart TD
  D["Estación B17"] --> G["devices/B17/gps"]
  D --> T["devices/B17/sensor"]
  G --> K[raw.gps] --> P[(GPS)]
  T --> S[raw.sensor] --> Q[(Sensor)]
  G -.-> R["Reenvío idéntico"]
  R -.-> K
```

## 2. Comprueba ambas lecturas

```bash
check_lab() {
  docker compose exec -T "dealdata-$1" python - \
    --compose-event-layer "$1" --device-id "$id" < scripts/check-architecture.py
}
check_lab gps
check_lab sensor
```

Busca `ok: persisted gps event` y `ok: persisted sensor event` con el mismo identificador. El script comprueba el rechazo anónimo, consulta cada API por APISIX y elimina la sesión local temporal.

## 3. Repite con la misma identidad

```bash
publish_lab gps "$gps"
check_lab gps
```

Conserva `id`, `stamp` y `gps` sin cambios. Debe haber una sola posición. Repetir el primer paso crearía otra estación e invalidaría la comparación.

[Identidad, validación y persistencia](02-contracts.md) · [Taller · Validar una estación de campo](20-field.md) · [Práctica 1 · ¿Cuántas mediciones?](30-replay.md)

---

← [Registrar un dispositivo sin perder cambios](11-registry.md) · [ArchiDEAL](README.md) · [Recuperar una versión anterior de un objeto](13-rustfs.md) →
