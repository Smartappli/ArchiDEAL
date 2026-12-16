# Primera sesión local

[IoARR](README.md) · [Français](../fr/10-start.md) · [English](../en/10-start.md) · [Deutsch](../de/10-start.md) · [Nederlands](../nl/10-start.md) · **Español** · [Português](../pt/10-start.md)

**A · 25 min** — Al terminar, podrás localizar una medición por su identificador. Inicia Docker y trabaja en una carpeta privada. La primera vez, reserva algo más de tiempo para descargar las imágenes.

## 1. Comprueba las herramientas

Usa Bash, Python 3.12 o posterior y Docker Compose v2 o posterior. En Windows usa una terminal Linux de WSL con acceso a Docker. Los scripts de shell requieren finales de línea LF.

```bash
git --version
docker version
docker compose version
python --version
openssl version
make --version
```

Si ya tienes el repositorio, ve a su raíz y omite la clonación. Anota el identificador del commit.

```bash
git clone https://github.com/Smartappli/IoARR.git
cd IoARR
git rev-parse --short HEAD
```

Crea un entorno virtual para el validador. Si es necesario usa `python3` en el primer comando.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install PyYAML
python -c 'import yaml; print(yaml.__version__)'
```

## 2. Inicia los servicios

`bootstrap` genera secretos con OpenSSL y evita sobrescribir `.env`. Revisa cualquier archivo existente antes de cargarlo en Bash. Mantenlo fuera de Git. Si 8080 está ocupado, cambia `IOARR_HTTP_PORT` antes de `make up`.

```bash
test -f .env || make bootstrap
make config
make validate
make up
make ps
```

## 3. Confirma el resultado

```bash
set -a
source .env
set +a
base="http://127.0.0.1:${IOARR_HTTP_PORT}"
python scripts/check-architecture.py --health-only
curl -fsS "$base/ioarriot/healthz"
```

Abre `http://127.0.0.1:8080/` con el puerto elegido. Recarga con el panel Red abierto. Las peticiones a los módulos deben mantener el mismo origen. Ver la página aún no demuestra que lleguen las mediciones.

```bash
make smoke
```

Espera el mensaje `IoARR end-to-end smoke test passed`. Guarda el identificador `ioarr-smoke-…`. Si falla, registra el primer paso fallido y las últimas líneas del servicio afectado.

```bash
docker compose ps --all
docker compose logs --tail 60 apisix apisix-bootstrap
docker compose logs --tail 60 mqtt-kafka-bridge
```

Mantén el entorno activo para las dos lecciones siguientes. Al terminar, este comando conserva los volúmenes.

```bash
make down
```

[Registrar un dispositivo sin perder cambios](11-registry.md) · [Publicar una posición y una temperatura](12-events.md) · [Diagnóstico por síntoma](42-troubleshooting.md)

---

← [Usar la consola del operador](06-interface.md) · [IoARR](README.md) · [Registrar un dispositivo sin perder cambios](11-registry.md) →
