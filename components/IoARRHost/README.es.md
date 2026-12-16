# IoARRHost

[English](README.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Nederlands](README.nl.md) · **Español** · [Português](README.pt.md)

[![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![GitHub Pages](https://img.shields.io/badge/docs-IoARR-006451)](https://smartappli.github.io/IoARR/)

[IoARR](../../README.es.md) · [Manual](https://smartappli.github.io/IoARR/es/) · [Prácticas interactivas](https://smartappli.github.io/IoARR/lab.html#es/35-release)

¿Qué versión publicaste y cuál está en ejecución? IoARRHost mantiene el catálogo de aplicaciones de [Smartappli/IoARR](../../README.es.md) y conserva los metadatos de cada versión publicada. También comprueba el estado de los servicios y gestiona las rutas de Apache APISIX. Granian ejecuta la aplicación Django 6 mediante ASGI.

Publicar una versión fija las huellas de las imágenes y los perfiles de ejecución verificados. Desplegar una versión revisada en Kubernetes exige una petición explícita a la API de ejecución. Un proceso y un controlador aislado reconcilian el estado de forma asíncrona. La creación de imágenes, los dominios propios y las cuotas por inquilino quedan fuera del servicio.

## Funciones y arquitectura

Registra módulos activables (`apps.hosting.Module`), sincroniza el estado de las aplicaciones con GitHub y publica rutas de APISIX bajo demanda o con webhooks firmados de GitHub.

```mermaid
flowchart TD
  GitHub["Smartappli/IoARR"] -->|webhook / API| App["Django 6 ASGI + Granian"]
  App --> Hosting["apps.hosting"]
  App --> Gateway["apps.gateway"]
  App --> Valkey["Valkey"]
  Gateway -->|Admin API| APISIX["Apache APISIX"]
  APISIX --> Services["Servicios de destino"]
  Hosting --> Queue[("Cola de operaciones")]
  Queue --> Worker["process_runtime_operations"]
  Worker -->|TLS| Controller["runtime-controller"]
  Controller --> Kubernetes
```

| Directorio | Función |
| --- | --- |
| [`ioarrhost/settings/`](ioarrhost/settings/) | Ajustes (`base`, `dev`, `prod`, `env`) |
| [`apps/hosting/`](apps/hosting/) | Catálogo y API REST de módulos, aplicaciones, versiones y conjuntos de datos |
| [`apps/gateway/`](apps/gateway/) | Integración y orquestación de GitHub y APISIX |
| [`infra/apisix/`](infra/apisix/) | Ejemplo de ruta para APISIX autónomo |

## Rutas principales

### Estado y pasarela

- `GET /api/gateway/health/live/` — solo el proceso local, sin dependencias externas.
- `GET /api/gateway/health/ready/` — PostgreSQL + Valkey. `503` si falla cualquiera de los dos.
- `GET /api/gateway/health/` — alias de compatibilidad para la disponibilidad.
- `POST /api/gateway/github/sync/` — obtiene el último commit de un repositorio autorizado. El nombre debe coincidir con la configuración. La rama se pasa a GitHub como parámetro de consulta.
- `GET /api/gateway/github/repositories/` — repositorios, eventos autorizados, módulos asociados y rutas públicas.
- `POST /api/gateway/github/webhook/` — publicación firmada de rutas. Cabeceras obligatorias — `X-Hub-Signature-256`, `X-GitHub-Event`, `X-GitHub-Delivery`. Cada entrega se procesa como máximo una vez en 24 horas.

### Vista previa y publicación de rutas APISIX

`POST /api/gateway/apisix/publish/`

1. `dry_run=true` — previsualiza el contenido sin llamar a la API de administración de APISIX. El cuerpo y la cabecera `ETag` contienen el mismo ETag fuerte determinista.
2. `dry_run=false` — envía el mismo ETag en `If-Match`. APISIX recibe el contenido que superó la comparación.

| HTTP | Motivo |
| --- | --- |
| `428` | Falta la precondición |
| `400` | ETag no válido |
| `412` | Contenido modificado tras la vista previa |
| `409` · `code=module_disabled` | Módulo desactivado en la base. También bloquea la vista previa y no recurre al manifiesto. |
| `400` · `code=module_unknown` | Identificador ausente de la base y los manifiestos |
| `409` · `code=module_not_production_ready` | Producción exige un manifiesto revisado con `production_ready=true` |

Las rutas de producción heredan los complementos de supervisión. Solo IoARRHost, IoARRIoT y las tres capas de IoARRData reciben el token OIDC en `Authorization` y lo verifican por introspección. Los demás destinos eliminan `Authorization` y `X-Forwarded-Access-Token`. En desarrollo se conserva la cabecera de autorización y solo se activa OpenTelemetry con un recopilador local.

Antes de previsualizar y publicar, IoARRHost rechaza rutas ambiguas o codificadas y coincidencias exactas, superiores o subordinadas con rutas iniciales u otros módulos activos. Solo la inicialización puede crear o sustituir sus rutas, incluso si coinciden el identificador, la ruta y el destino. Se reservan los siguientes prefijos.

`/oauth2` · `/healthz` · `/readyz` · `/apisix` · `/ioarrhost` · `/ioarriot` · `/ioarrdata`

### Catálogo y administración

- `GET/POST /api/hosting/modules/` — gestionar módulos alojados.
- `GET/POST /api/hosting/tools/` — herramientas vinculables a varios módulos.
- `GET/POST /api/hosting/applications/` — aplicaciones con varios módulos, sin despliegue automático.
- `POST /api/hosting/autodiscover/` — detectar módulos, herramientas y aplicaciones desde los manifiestos.
- `GET /hosting/manage/` — gestionar módulos, herramientas, conjuntos visibles, aplicaciones y detección.
- `POST /i18n/setlang/` — cambiar el idioma de la interfaz.

### Despliegues de Kubernetes

- `GET /api/hosting/runtime-environments/` — entornos autorizados y capacidades.
- `GET/POST /api/hosting/deployments/` — estado deseado y observado, creación asíncrona. Filtros — `application_id`, `environment`, `observed_state`, `active=true|false`. [IoARRInterface](../IoARRInterface/README.es.md) recorre todas las páginas activas para evitar que las bajas oculten despliegues gestionables.
- `GET/PATCH/DELETE /api/hosting/deployments/{uuid}/` — consultar, configurar de forma condicional o retirar con un ETag fuerte.
- `POST /api/hosting/deployments/{uuid}/actions/` — `start`, `stop`, `restart`, `scale` (según las capacidades del entorno).
- `GET /api/hosting/deployments/{uuid}/operations/` · `GET /api/hosting/operations/{uuid}/` — historial persistente. Las operaciones activas aparecen primero para reanudar el seguimiento tras recargar.
- `POST /api/hosting/deployments/{uuid}/log-requests/` — una sola captura temporal y limitada de registros de un componente por despliegue. Permite acciones, configuración y retirada simultáneas.

### Conjuntos de datos y gestión de identidades

- `GET/POST /api/hosting/datasets/` — catálogo y listas de visibilidad.
- `GET /api/hosting/dataset-principals/` · APISIX `GET /ioarrhost/api/hosting/dataset-principals/` — directorio exclusivo del personal para editar ACL. Devuelve identificadores, etiquetas, correos necesarios, estados, tipos de identidad, grupos y un indicador independiente del permiso de aprovisionamiento OIDC. Excluye atributos OIDC, listas de permisos y tokens.
- `GET/POST /api/iam/users/` — usuarios, grupos, permisos y `set-password`.
- `GET/POST /api/iam/oidc-identities/` — consultar y crear identidades técnicas OIDC para ACL, solo superusuarios.
- `GET/POST /api/iam/groups/` — grupos, roles y permisos.
- `GET /api/iam/permissions/` — catálogo de permisos de Django.
- `GET /iam/manage/` — consola de administración IAM.

## SDK de cliente para herramientas y aplicaciones

Ejecuta los ejemplos desde `components/IoARRHost`. `YOUR_TOKEN` es un marcador. Mantén las credenciales locales fuera de Git.

### R · [`sdk/r/ioarrhostR`](sdk/r/ioarrhostR/)

- `ioarrhost_client(base_url, token)`
- `create_tool(...)`, `update_tool(...)`, `list_tools(...)`
- `create_application(...)`, `update_application(...)`, `list_applications(...)`

```r
# install.packages(c("httr2", "jsonlite"))
source("sdk/r/ioarrhostR/R/client.R")

client <- ioarrhost_client("http://localhost:8000", token = "YOUR_TOKEN")

create_tool(
  client,
  name = "Backoffice",
  slug = "backoffice",
  description = "Administration",
  module_ids = c(1, 2),
  enabled = TRUE
)

create_application(
  client,
  name = "Storefront",
  slug = "storefront",
  description = "E-commerce",
  module_ids = c(1),
  enabled = TRUE
)
```

### Python · [`sdk/python`](sdk/python/)

```python
from ioarrhost_sdk import IoARRHostClient

client = IoARRHostClient("http://localhost:8000", token="YOUR_TOKEN")

client.create_tool(
    name="Backoffice",
    slug="backoffice",
    description="Administration",
    module_ids=[1, 2],
    enabled=True,
)

client.create_application(
    name="Storefront",
    slug="storefront",
    description="E-commerce",
    module_ids=[1],
    enabled=True,
)
```

### Rust · [`sdk/rust/ioarrhost-sdk`](sdk/rust/ioarrhost-sdk/)

```rust
use ioarrhost_sdk::IoARRHostClient;

fn demo() -> Result<(), reqwest::Error> {
    let client = IoARRHostClient::new("http://localhost:8000", Some("YOUR_TOKEN".to_string()));

    client.create_tool("Backoffice", "backoffice", "Administration", vec![1, 2], true)?;
    client.create_application("Storefront", "storefront", "E-commerce", vec![1], true)?;
    Ok(())
}
```

### Go · [`sdk/go/ioarrhost-sdk`](sdk/go/ioarrhost-sdk/)

```go
package main

import (
    "fmt"

    ioarrhostsdk "github.com/Smartappli/IoARR/components/IoARRHost/sdk/go/ioarrhost-sdk"
)

func main() {
    client := ioarrhostsdk.NewClient("http://localhost:8000", "YOUR_TOKEN")
    resp, err := client.CreateTool("Backoffice", "backoffice", "Administration", []int{1, 2}, true)
    if err != nil {
        panic(err)
    }
    fmt.Println(string(resp))
}
```

### Julia · [`sdk/julia/IoARRHostSDK.jl`](sdk/julia/IoARRHostSDK.jl/)

```julia
using IoARRHostSDK

client = IoARRHostClient("http://localhost:8000"; token="YOUR_TOKEN")
create_tool(client; name="Backoffice", slug="backoffice", description="Administration", module_ids=[1, 2], enabled=true)
```

### Java · [`sdk/java/ioarrhost-sdk`](sdk/java/ioarrhost-sdk/)

```java
import io.ioarrhost.sdk.IoARRHostClient;
import java.util.List;

IoARRHostClient client = new IoARRHostClient("http://localhost:8000", "YOUR_TOKEN");
String response = client.createTool("Backoffice", "backoffice", "Administration", List.of(1, 2), true);
System.out.println(response);
```

## Manifiestos de alojamiento y pasarela

| Origen | Obligatorios | Opcionales |
| --- | --- | --- |
| `manifests/modules/*.json` | `name`, `slug`, `image` | `branch`, `repository_owner`, `repository_name`, `source_path`, `deployment_target`, `public_path`, `upstream_host`, `upstream_port`, `healthcheck_path`, `contract_topics`, `production_ready`, `enabled` |
| `manifests/tools/*.json`, `manifests/applications/*.json` | `name`, `slug` | `description`, `enabled`, `module_slugs`, `version` (SemVer), `version_notes` |

Manifiestos de repositorios ([`manifests/repositories/*.json`](manifests/repositories/))

- `repository_full_name`, `allowed_events`
- `source_dependency` (`type`, `repository_full_name`, `versioning`, `version`, `ref`, `commit_sha`)
- `path_mappings` (`prefix`, `module_slug`)
- `route_defaults` (`module_slug`, `public_path`, `upstream_host`, `upstream_port`)

La detección crea o actualiza `Module`, `Tool` y `HostedApplication`, sincroniza vínculos y registra una versión inmutable si se incluye `version`. La revisión solo avanza si cambian los metadatos, vínculos o la versión actual. Repetir el contenido no cambia nada. Reutilizar el número con notas distintas revierte la detección.

Los manifiestos de repositorio asocian webhooks de GitHub con módulos y definen rutas predeterminadas de APISIX sin crear registros en la base. Cada `source_path` de `Smartappli/IoARR` requiere una entrada en `path_mappings`.

### Idiomas de la interfaz de gestión

`/hosting/manage/` — El selector ofrece árabe, chino simplificado, inglés, francés, ruso y español.

[`locale/<lang>/LC_MESSAGES/django.po`](locale/)

## Versiones de herramientas y aplicaciones

`Tool` / `HostedApplication` — versión actual (`current_version`), fecha de publicación (`released_at`), historial (`versions`). Filtro — `?current_version=<semver>`.

- `GET /api/hosting/tools/{id}/versions/`
- `POST /api/hosting/tools/{id}/versions/` — `{ "version": "1.2.3", "notes": "...", "source": "manual" }`
- `GET /api/hosting/applications/{id}/versions/`
- `POST /api/hosting/applications/{id}/versions/` — `If-Match` (ETag fuerte actual de la aplicación).

| HTTP | Resultado de la publicación |
| --- | --- |
| `201` | Nueva versión. Solo la publicación actualiza los dos campos de solo lectura del catálogo. |
| `200` | Mismo número, `notes` y `source`. Devuelve la versión existente sin alterar fechas, revisión o versión activa ni emitir eventos. |
| `409` · `code=version_conflict` | Metadatos distintos para el mismo número. Sin cambios. |

El historial, la captura protegida por hash, la referencia del catálogo y el incremento de `HostedApplication.revision` forman una operación atómica. El mismo bloqueo de fila protege `If-Match`. Las respuestas correctas incluyen el ETag actual, incluso si se repite la petición con la revisión vigente. Todas las imágenes y perfiles deben ser aptos para el despliegue.

## Ejecución en Kubernetes

La API de ejecución devuelve `503` hasta definir `IOARRHOST_RUNTIME_ENABLED=true`. El servidor web valida los perfiles y guarda las operaciones de forma persistente sin credenciales de Kubernetes. Un proceso independiente reserva una operación en cola y llama al controlador interno mediante TLS con un token Bearer. Elige la ejecución continua o única.

```bash
python manage.py process_runtime_operations
python manage.py process_runtime_operations --once
```

| Ruta del proceso | Comprobación |
| --- | --- |
| `/health/ready` | Ciclo reciente y acceso a la base de la cola |
| `/health/live` | Fallo tras dos plazos de latido para que Kubernetes reinicie un proceso bloqueado |
| `/metrics` | Tamaño y antigüedad de la cola por estado, tipos de operación, reservas caducadas y fallos activos del controlador |

El proceso usa una interfaz dedicada. Las etiquetas excluyen identificadores de aplicación, despliegue e idempotencia. El controlador también expone `/metrics` por TLS para comprobar el acceso a Kubernetes. La NetworkPolicy solo permite el acceso de Prometheus.

### Ciclo de vida de una operación

Cada cambio exige una `Idempotency-Key` de 8 a 128 caracteres permitidos. Usa el ETag de `HostedApplication` para crear y el del despliegue para configurar, ejecutar acciones, solicitar registros o eliminar. `202` indica que la operación está en cola. Consulta la operación para conocer el resultado final.

Cada módulo registrado al publicar debe cumplir estas condiciones.

1. Módulo activo, destino Kubernetes e identificador compatible con el entorno.
2. Imagen inmutable permitida por la política del entorno (`repository@sha256:<64 hex>`).
3. Perfil activo y verificado cuya huella coincide exactamente con el puerto, sonda, recursos, claves de configuración y reglas de red.

El entorno limita las capturas de registros. La caché las elimina tras cinco minutos. La respuesta incluye `Cache-Control: private, no-store`. Los dominios propios exigen una transacción común para DNS, certificados y retornos OIDC. El controlador rechaza dominios y FQDN en `network_egress` mientras la red no pueda aplicar esas reglas.

El controlador elimina su ConfigMap de estado cuando desaparecen los Deployments, Services, HPA y ConfigMaps de los componentes. Repetir `DELETE` sin estado solo recrea datos temporales de limpieza. La admisión de despliegues nuevos recupera registros antiguos con `phase=deleted` para conservar la cuota del espacio de nombres.

### Configuración del controlador y del proceso

```bash
IOARRHOST_RUNTIME_ENABLED=true
IOARRHOST_RUNTIME_CONTROLLER_URL=https://runtime-controller.internal
IOARRHOST_RUNTIME_CONTROLLER_TOKEN=<secret>
IOARRHOST_RUNTIME_CONTROLLER_TIMEOUT_SECONDS=15
IOARRHOST_RUNTIME_CONTROLLER_CA_FILE=/var/run/runtime-controller-ca/ca.crt
IOARRHOST_RUNTIME_WORKER_METRICS_BIND=127.0.0.1
IOARRHOST_RUNTIME_WORKER_METRICS_PORT=9102
IOARRHOST_RUNTIME_WORKER_HEARTBEAT_TIMEOUT_SECONDS=90
```

En producción, solo se comparte con el servidor web el indicador de activación. El proceso monta el token del controlador y el paquete de CA. Solo el pod del controlador posee permisos de Kubernetes en el espacio aislado de la aplicación.

Un `Lease` de Kubernetes serializa `deploy`, `action` y `undeploy` por despliegue. El controlador renueva el bloqueo durante los cambios, solo asume uno abandonado tras su caducidad y lo libera con precondiciones de Kubernetes. Las lecturas de estado y registros no requieren bloqueo.

- `RUNTIME_CONTROLLER_LEASE_DURATION_SECONDS` — 30 s
- `RUNTIME_CONTROLLER_LEASE_ACQUIRE_TIMEOUT_SECONDS` — 10 s → `429 runtime_busy` (el proceso reintenta)

### Referencias a secretos

Se prohíben valores sensibles en `configuration`. Solo se admiten nombres canónicos de `RuntimeEnvironment.policy.allowed_secret_refs` en `secret_refs`. El controlador resuelve cada nombre como `<RUNTIME_CONTROLLER_SECRET_NAME_PREFIX>-<name>`. Nunca incluyas `ioarrapp-` en una referencia.

El controlador no puede leer Secrets. Solo tiene permiso `get` en el ConfigMap del operador `ioarrhost-runtime-secret-catalog` en otro espacio de nombres. Antes de un cambio, cada entrada JSON debe indicar el nombre resuelto y las claves de entorno permitidas, sin valores secretos. Un catálogo vacío o una entrada ausente o incoherente bloquea el cambio. Kubernetes comunica los Secrets o claves que faltan durante el despliegue sin revelar sus valores.

Crea los Secrets reales, sustituye el catálogo inmutable y sincroniza los mismos nombres lógicos con el entorno.

```bash
python manage.py provision_runtime_environment \
  --allowed-secret-ref database \
  --allowed-secret-ref shared-api
```

- Sin opciones — crear una lista vacía al inicio o conservar la actual.
- `--allowed-secret-ref` — sustituir toda la lista.
- `--clear-allowed-secret-refs` — vaciar expresamente la lista.

## Gestión de herramientas y aplicaciones

### Filtros de módulos

- `?enabled=true|false`
- `?repository=Smartappli/IoARR` · `?repository=IoARR`
- `?repository_owner=Smartappli` · `?repository_name=IoARR`
- `?deployment_target=compose|kubernetes|swarm|external`
- `?has_public_route=true|false`

### Filtros de herramientas y aplicaciones

- `?enabled=true|false`
- `?module_slug=<slug>`
- `?search=<text>` — nombre, slug, descripción, slug del módulo

### Vínculos con módulos

- `POST /api/hosting/tools/{id}/attach-module/` → `{ "module_id": <id> }`
- `POST /api/hosting/tools/{id}/detach-module/` → `{ "module_id": <id> }`
- `GET /api/hosting/tools/{id}/modules/`
- `POST /api/hosting/applications/{id}/attach-module/` → `{ "module_id": <id> }`
- `POST /api/hosting/applications/{id}/detach-module/` → `{ "module_id": <id> }`
- `GET /api/hosting/applications/{id}/modules/`

Cada `HostedApplication` tiene una `revision` positiva de solo lectura y un ETag fuerte como `"3"` en la respuesta de detalle. Envía ese valor exacto en `If-Match` para cambios, publicaciones y vínculos. Un cambio efectivo incrementa la revisión e intenta notificar a Core NATS si está activo. Repetir una vinculación o desvinculación ya realizada no tiene efecto.

`PATCH` · `PUT` · `DELETE` · `attach-module` · `detach-module` · publicación

- `428` — cabecera ausente
- `400` — ETag débil o mal formado
- `412` — revisión obsoleta, se devuelve el ETag actual

## Inicio local

Desde `components/IoARRHost`, copia la plantilla si hace falta, sustituye los marcadores e inicia Compose.

```bash
test -f .env || cp .env.example .env
```

```bash
docker compose up
```

- Granian ASGI — [http://localhost:8000](http://localhost:8000). Al iniciar se ejecutan `migrate` + `collectstatic`.
- SQLite — `IOARRHOST_DB_PATH` (`/data/db.sqlite3`).
- `valkey` — comprobación de estado y volumen persistente.
- APISIX espera a que la API de Django esté operativa antes de exponer las rutas.

## Seguridad y producción

- Sustituye todos los marcadores, incluido `replace-me`. Expón solo APISIX al exterior.
- `DJANGO_ALLOWED_HOSTS` — un valor vacío o `*` impide el inicio.
- `IOARRHOST_API_TOKENS` — lectura de cuentas de servicio. `IOARRHOST_ADMIN_API_TOKENS` — administración.
- OIDC — `IOARRHOST_OIDC_INTROSPECTION_URL`, `IOARRHOST_OIDC_ISSUER`, `IOARRHOST_OIDC_AUDIENCE`, `IOARRHOST_OIDC_READ_GROUPS`, `IOARRHOST_OIDC_ADMIN_GROUPS` y credenciales confidenciales del cliente.

La introspección comprueba actividad, emisor, audiencia y pertenencia al grupo antes de autenticar. Solo el atributo de primer nivel definido por `IOARRHOST_OIDC_GROUPS_CLAIM` (por defecto `groups`) otorga acceso de grupo. Los atributos siguientes no conceden privilegios. Las ACL directas persistentes requieren aprovisionamiento independiente.

`scope` · `scp` · `roles` · `realm_access.roles`

### APISIX

- `APISIX_ROUTE_ALLOWED_UPSTREAM_HOSTS` y/o `APISIX_ROUTE_ALLOWED_UPSTREAM_SUFFIXES`
- `APISIX_ROUTE_ALLOWED_UPSTREAM_PORTS`
- `APISIX_ROUTE_ALLOWED_UPSTREAMS` — pares exactos `host:port`

Exige un nombre DNS dentro del dominio autorizado, un puerto permitido y un par explícito para evitar combinaciones cruzadas. Se rechazan direcciones IP, `localhost` y metacaracteres. Sin política explícita se bloquea la publicación dinámica en producción. En desarrollo se usan los manifiestos y `APISIX_UPSTREAM_HOST`. `APISIX_ROUTE_RESERVED_PATH_PREFIXES` amplía los prefijos reservados integrados.

**`409` · `code=route_revocation_unavailable`**

IoARRHost considera que cualquier `Module` con los tres campos de enrutamiento completos puede estar publicado. Bloquea la desactivación, eliminación y modificación del nombre, ruta o destino. Los demás metadatos se pueden editar. Se pueden eliminar módulos sin ruta pública. Una retirada externa no levanta el bloqueo. Retirar una ruta requiere un `DELETE` de APISIX autorizado con precondición y auditoría persistente. La API de administración directa omite estas garantías y exige un procedimiento separado.

### Webhooks, base de datos y dependencias

- GitHub — `GITHUB_WEBHOOK_SECRET`, `GITHUB_ALLOWED_REPOSITORIES=Smartappli/IoARR`, `X-GitHub-Delivery` (deduplicación durante 24 horas).
- Producción exige PostgreSQL y rechaza SQLite — `IOARRHOST_DATABASE_SSLMODE=verify-full`, `IOARRHOST_DATABASE_SSLROOTCERT`.
- La imagen instala `requirements.lock` con `--require-hashes`. Tras actualizar dependencias, genera el archivo desde `uv.lock`.

```bash
uv export --frozen --no-dev --no-emit-project --format requirements.txt --output-file requirements.lock
```

## ASGI, caché y sesiones

- Solo ASGI, sin punto de entrada WSGI — `ioarrhost.asgi:application`.
- `granian --interface asgi ioarrhost.asgi:application`
- `SESSION_ENGINE=django.contrib.sessions.backends.cached_db` — persistencia en base de datos y caché Valkey.
- `CACHES["default"]` → `VALKEY_URL`. Solo desarrollo aislado — `redis://valkey:6379/1`. Producción requiere TLS (`rediss://<host>:6380/1`).
- Archivos estáticos — `ServeStatic` + `CompressedManifestStaticFilesStorage`.

## Mensajería interna (NATS)

| Variable | Valor predeterminado |
| --- | --- |
| `NATS_URL` | `nats://nats:4222` |
| `NATS_STREAM` | `ioarrhost` |
| `NATS_SUBJECT_PREFIX` | `ioarrhost` |
| `NATS_ENABLED` | `false` |

Asuntos de eventos entre servicios

- `ioarrhost.hosting.module.created`
- `ioarrhost.hosting.tool.version-released`
- `ioarrhost.gateway.route.publish.requested`

Consumidor — `python -m apps.common.events.worker`.

## Flujos de GitHub

El monorepositorio ejecuta [Component CI](../../.github/workflows/components.yml). Las siguientes definiciones del directorio `.github/workflows/` del componente describen las verificaciones independientes.

- [CI Django IoARRHost](.github/workflows/ci.yml) — Linux, macOS, Windows · Python 3.12–3.14 · verificación de migraciones, pruebas, cobertura y compilación (`coverage.xml`).
- [SonarCloud](.github/workflows/sonarcloud.yml) — Ubuntu, Python 3.14, `SonarSource/sonarqube-scan-action`, [`sonar-project.properties`](sonar-project.properties).
- [Validate APISIX Routes](.github/workflows/apisix-routes-validate.yml) — validar el JSON y las rutas principales, IoARRIoT e IoARRData.
- [Validate Hosting Manifests](.github/workflows/hosting-manifests-validate.yml) — comprobar manifiestos, rutas de APISIX, análisis de Renovate y etiquetas estrictas para `production_ready=true`.
- [Pre-commit](.github/workflows/pre-commit.yml) — `uv run pre-commit run --all-files --show-diff-on-failure` (Ruff `--select ALL`, `ruff-format`).

Estos comandos se ejecutan en una máquina aislada de integración continua. La opción `--system` instala los paquetes en el entorno de Python de esa máquina.

```bash
uv pip install --system -r requirements.txt
uv pip install --system -e .
uv pip install --system coverage
uv run python manage.py makemigrations --check --dry-run
DJANGO_SETTINGS_MODULE=ioarrhost.settings.test uv run coverage run manage.py test tests --verbosity 2
uv run coverage report --fail-under=80
uv run coverage xml -o coverage.xml
```

### Automatización de dependencias

- [Dependabot](.github/dependabot.yml) — semanal (Python, Rust, Go, Docker Compose, GitHub Actions). `runtime-risk` — pip de la raíz, Compose y Actions.
- [Renovate](.github/workflows/renovate.yml) — las expresiones regulares detectan imágenes Docker en `manifests/modules/*.json` (`smartappli-ghcr`, `public-image`). Aprueba las versiones mayores en el Dependency Dashboard. Para permisos y activaciones usa preferentemente `secrets.RENOVATE_TOKEN` con `github.token` como alternativa.
- [`manifests/repositories/ioarr.json`](manifests/repositories/ioarr.json) — fija el origen mediante el SHA del commit de Git.
- Las etiquetas implícitas, `latest` y `local-placeholder` requieren `production_ready=false`. En producción usa una etiqueta de versión explícita o un hash.

## Visibilidad de los conjuntos de datos

Inicia sesión en `/hosting/manage/`. Las entradas deben estar activas (`enabled=true`) y asignadas directamente (`dataset.users`) o por grupo (`dataset.groups`). Los superusuarios ven todas las entradas activas. La API aplica las mismas restricciones a las cuentas sin privilegios de personal. El personal ve y edita el catálogo completo.

- Filtros — `enabled`, `module_slug`, `search`, `ordering`.
- Solo personal — `user_id`, `group_id`, ACL `user_ids`, `group_ids`.
- Escribir exige permisos de personal o un token administrativo equivalente.

Las listas solo regulan la visibilidad del catálogo. [IoARRData](../IoARRData/README.es.md) comprueba su propio grupo administrador para los eventos GPS y Sensor de todo el servicio, sin distinción por conjunto, objeto observado o fila.

### Crear una identidad OIDC estable

Las ACL directas usan una clave local estable derivada de `issuer + sub`. Se ignora el campo mutable `preferred_username`. El atributo `groups` puede corresponder a grupos Django existentes. Un token de servicio estático conserva su `username` técnico y no ve entradas sin identidad o grupo local coincidente.

Tras `python manage.py migrate`, un superusuario o un token de `IOARRHOST_ADMIN_API_TOKENS` puede enviar esta petición sin secretos.

`POST /api/iam/oidc-identities/`

```json
{
  "issuer": "https://identity.example.com/realms/ioarr",
  "subject": "248289761001",
  "display_name": "Ada Operator",
  "email": "ada@example.com"
}
```

El valor `issuer` debe coincidir exactamente con `IOARRHOST_OIDC_ISSUER`. Usa HTTPS canónico con esquema y servidor en minúsculas, sin credenciales, consulta, fragmento, segmentos de punto o doble punto ni puerto 443 explícito. Una configuración ausente, inválida o distinta devuelve `400`. El sujeto no puede estar vacío ni tener espacios en los extremos.

La API calcula `oidc:<sha256(issuer + NUL + sub)>` y asocia la clave a un `User` técnico de Django sin permisos de personal, privilegios de superusuario ni contraseña utilizable. Rechaza los campos extra, incluida la clave calculada, las contraseñas y los tokens OIDC.

- `201` — `created=true`, `user_id`, `acl_username`.
- `200` — `created=false`. Solo pueden cambiar `display_name` y `email`. Consulta `metadata_updated`.
- `409` — clave local ocupada o vínculo incoherente.
- `GET /api/iam/oidc-identities/` — identidades y etiquetas legibles (`Cache-Control: no-store`).

Añade el `user_id` recibido a `user_ids` en un `PATCH` del conjunto de datos con el ETag actual en `If-Match`. `GET /api/iam/users/` incluye un campo legible `oidc_identity` que admite valores nulos. La API de usuarios devuelve `409` al cambiar el nombre o los privilegios, asignar una contraseña o eliminar la cuenta técnica.

`oidc_identity` → `display_name`, `email`, `issuer`, `subject`, `label`.

### Eliminar una identidad OIDC

`DELETE /api/iam/oidc-identities/{id}/` · `Cache-Control: no-store`

Solo los superusuarios pueden llamar a esta ruta. Envía la petición sin cuerpo. La API bloquea la identidad y el usuario. Una ACL directa, grupo, permiso o vínculo incorrecto con la cuenta esperada sin contraseña ni privilegios impide la eliminación con `409`. De lo contrario se eliminan ambos registros de forma atómica (`204`). Repetir la petición devuelve `404`.

`iam.oidc_acl_identity.deprovisioned` — solo identificadores locales, clave opaca de ACL y actor. Nunca incluye el `subject` original.

### Revisiones y auditoría de datos

El detalle incluye `revision`, `updated_at` y un ETag fuerte. Envíalo en `If-Match` para `PATCH`, `PUT` y `DELETE`. IoARRInterface pide confirmación antes de eliminar. Las etiquetas ausentes, inválidas y obsoletas devuelven respectivamente `428`, `400` y `412`. Si la etiqueta está obsoleta, la respuesta incluye el ETag y la revisión actuales. Solo una coincidencia exacta elimina la entrada (`204`).

Con Core NATS activo, las altas, cambios y bajas intentan emitir `hosting.dataset.*` con actor y revisión. La configuración base de Kubernetes usa `NATS_ENABLED=false`. Estas notificaciones de desarrollo carecen de buzón transaccional y confirmación persistente. El [paso a producción](../../docs/production-readiness.md) exige un registro de auditoría persistente asociado al actor y a la petición, con pruebas de recuperación.
