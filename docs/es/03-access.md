# Acceso, rutas y aislamiento

[ArchiDEAL](README.md) · [Français](../fr/03-access.md) · [English](../en/03-access.md) · [Deutsch](../de/03-access.md) · [Nederlands](../nl/03-access.md) · **Español** · [Português](../pt/03-access.md)

## Seguir una petición del navegador

Ejecuta estos bloques después del paso 3 en la terminal con `base`. Compara las rutas de salud y la colección protegida.

```bash
for path in / /dealhost/api/gateway/health/ready/ /dealiot/healthz \
  /dealdata/core/health/ready/ /dealdata/gps/health/ready/ \
  /dealdata/sensor/health/ready/; do
  curl -sS -o /dev/null -w "%{http_code} $path\n" "$base$path"
done
```

```bash
curl -sS -o /dev/null -w '%{http_code}\n' "$base/dealdata/sensor/api/wildfi/sensor/"
```

Espera seis respuestas `200` y después `403` en local. APISIX elimina el prefijo del módulo. Así `/dealiot/healthz` pasa a `/healthz`. El esquema original viaja en `X-Forwarded-Proto`.

```bash
docker compose config --services
docker compose config --networks
docker compose port apisix 9080
```

| Red local | Función | Ejemplos |
| --- | --- | --- |
| `edge` | Entrada web | APISIX, DEALInterface |
| `api` | Peticiones internas | APISIX, DEALData |
| `event` | Transporte de eventos | Kafka, DEALIoT |
| `ingest` | Ingesta MQTT | VerneMQ, DEALIoT |
| `data` | Persistencia | DEALData, PostgreSQL |
| `host` | Control de módulos | DEALHost, NATS, Valkey, etcd |

## Publicación de rutas

`apisix-bootstrap` instala las rutas iniciales en modo tradicional con etcd. DEALHost puede publicar rutas `module-` sin solapamiento. Ni siquiera un destino idéntico permite ocupar una ruta reservada. La revocación dinámica aún no existe. Evita publicaciones irreversibles en entornos compartidos.

[Primera sesión local](10-start.md) · [Preparar una decisión de puesta en servicio](05-production.md)

---

← [Identidad, validación y persistencia](02-contracts.md) · [ArchiDEAL](README.md) · [Supervisar del navegador a PostgreSQL](04-operations.md) →
