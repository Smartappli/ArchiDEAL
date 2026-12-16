# Registrar un dispositivo sin perder cambios

[IoARR](README.md) · [Français](../fr/11-registry.md) · [English](../en/11-registry.md) · [Deutsch](../de/11-registry.md) · [Nederlands](../nl/11-registry.md) · **Español** · [Português](../pt/11-registry.md)

**A · 15 min** — Abres la ficha de B17 para cambiarle el nombre. Mientras escribes, una compañera activa la estación. ¿Qué ocurre al guardar? Representa ambos papeles en la misma terminal y conserva la revisión inicial.

```mermaid
sequenceDiagram
    participant A as Operador A
    participant R as Registro
    participant B as Operador B
    A->>R: POST B17
    R-->>A: 201 ETag "1"
    B->>R: GET B17
    R-->>B: 200 ETag "1"
    A->>R: PATCH If-Match "1"
    R-->>A: 200 ETag "2"
    B->>R: PATCH If-Match "1"
    R-->>B: 412 device_revision_conflict
```

## 1. Crea una ficha de prueba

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

Comprueba `201`, el campo `revision` y la cabecera `ETag`. Conserva las comillas. Si el identificador existe, repite con otro dispositivo ficticio.

## 2. Reproduce y resuelve el conflicto

```bash
update_lab() {
  curl -si -X PATCH -H 'Content-Type: application/json' \
    -H "If-Match: $1" -d "$2" "$url"
}
update_lab '"1"' '{"status":"active"}'
update_lab '"1"' '{"display_name":"B18"}'
curl -si "$url"
```

La segunda escritura debe devolver `412`. El nombre sigue siendo B17 y el estado `active`. Vuelve a leer la ficha y compara los cambios. En este ejercicio descarta el cambio de nombre.

## 3. Retira la estación de prueba

```bash
curl -si -X DELETE -H 'If-Match: "2"' "$url"
curl -si "$url"
```

Espera `204` y una tercera revisión, y después `404` al volver a leer. Repite el ciclo con otro identificador mediante la comprobación del repositorio.

```bash
set -a
source .env
set +a
device="lab-reg-$(date +%s)"
python scripts/check-device-registry.py --device-id "$device"
```

---

← [Primera sesión local](10-start.md) · [IoARR](README.md) · [Publicar una posición y una temperatura](12-events.md) →
