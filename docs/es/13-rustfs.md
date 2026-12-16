# Recuperar una versión anterior de un objeto

[IoARR](README.md) · [Français](../fr/13-rustfs.md) · [English](../en/13-rustfs.md) · [Deutsch](../de/13-rustfs.md) · [Nederlands](../nl/13-rustfs.md) · **Español** · [Português](../pt/13-rustfs.md)

**B · 15 min** — Un proceso sustituye una imagen. ¿Puedes recuperar la versión anterior? Ejecuta la prueba desde la raíz del repositorio con Bash, OpenSSL y Docker. La prueba genera sus propias claves y volúmenes y elimina los volúmenes de prueba al terminar.

```bash
cd components/IoARRIoT
bash scripts/smoke-rustfs.sh
```

```mermaid
flowchart LR
  A["Cliente S3"] --> H["HAProxy · rustfs:9000"]
  H --> N1[(rustfs1)]
  H --> N2[(rustfs2)]
  H --> N3[(rustfs3)]
  H --> N4[(rustfs4)]
  P[Prometheus] --> X["Métricas · 8405"]
  X --> H
```

## Interpreta la prueba como experimento

| Paso | Resultado esperado |
| --- | --- |
| `rustfs-init` | 8 buckets, 6 con versiones |
| `put-object` × 2 | Misma clave, dos identificadores de versión |
| `get-object --version-id` | `first` |
| `get-object` | `second` |

La clave es `media-derived/test.txt`. En `scripts/smoke-rustfs.sh` localiza el identificador guardado antes de la segunda carga. La prueba termina con `RustFS S3 bucket and object version checks passed.`

## Inspecciona los cuatro nodos

Para usar volúmenes persistentes prepara el archivo local del paso 1 del tutorial de Flink. Ejecuta los dos bloques en la misma terminal desde `components/IoARRIoT`.

```bash
iot() { docker compose -f docker-compose.yml -f docker-compose.dev.yml "$@"; }
iot up -d --wait rustfs
iot run --rm --no-deps -T rustfs-init
iot ps
curl -fsS http://127.0.0.1:9000/health/ready
```

```bash
iot exec -T rustfs wget -qO- http://127.0.0.1:8405/metrics \
  | grep '^haproxy_server_status{' | grep 'state="UP"'
```

Cada serie `UP` debe valer 1. Abre `http://127.0.0.1:9001/rustfs/console/` con las claves locales. Los cuatro volúmenes comparten un host. Un fallo del host afectaría a todos.

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml down
```

[Seguir un trabajo de Flink hasta el almacenamiento](14-stream.md) · [Práctica 3 · Recuperar una versión](32-storage.md)

---

← [Publicar una posición y una temperatura](12-events.md) · [IoARR](README.md) · [Seguir un trabajo de Flink hasta el almacenamiento](14-stream.md) →
