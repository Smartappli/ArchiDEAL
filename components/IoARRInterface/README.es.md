# IoARRInterface

[English](README.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Nederlands](README.nl.md) · **Español** · [Português](README.pt.md)

[![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![GitHub Pages](https://img.shields.io/badge/docs-IoARR-006451)](https://smartappli.github.io/IoARR/)

[IoARR](../../README.es.md) · [Manual](https://smartappli.github.io/IoARR/es/) · [Prácticas interactivas](https://smartappli.github.io/IoARR/lab.html#es/31-revisions)

En IoARRInterface puedes localizar una estación, seguir un despliegue o buscar un conjunto de datos. La consola envía cada solicitud al módulo que gestiona esos datos. La lista siguiente te indica qué API se ocupa de cada tarea.

- [IoARRHost](../IoARRHost/README.es.md) — catálogo de aplicaciones, metadatos de versión inmutables, reconciliación asíncrona en Kubernetes, rutas de APISIX y comprobaciones de estado.
- [IoARRIoT](../IoARRIoT/README.es.md) — dispositivos, telemetría y operaciones en el borde de la red.
- [IoARRData](../IoARRData/README.es.md) — ingesta, catalogación y trazabilidad de datos.
- [IoARRInterface](../../docs/es/06-interface.md) — navegación entre las operaciones disponibles en cada API.

## Tecnologías

La consola utiliza Vite, React y TypeScript. Una única hoja de estilos global adapta el diseño al tamaño de la pantalla.

## Desarrollo local

Ejecuta estos comandos en `components/IoARRInterface`.

```bash
npm install
npm run dev
```

Abre [http://127.0.0.1:5173](http://127.0.0.1:5173).

## Pruebas e integración continua

```bash
npm run typecheck
npm run test:unit
npm run test:integration
npm run test:coverage
npm run build
```

Las pruebas unitarias cubren las sondas, el cliente de API del mismo origen, los fallos de autenticación y la normalización de errores. Las pruebas de integración muestran la consola React con respuestas controladas de los tres servicios. Comprueban la navegación, las lecturas y las escrituras sin exponer tokens Bearer al código del navegador.

Tras compilar, inicia el servidor de vista previa en el puerto `4173`.

```bash
npm run preview -- --host 127.0.0.1
```

En otra terminal, activa el entorno virtual de Python y ejecuta Selenium. GitHub Actions también comprueba tipos, pruebas y compilación en las solicitudes de incorporación y los envíos a `main`.

```bash
python -m pip install -r requirements-e2e.txt
npm run test:selenium
```

## Servicios locales de los módulos

Configura cada módulo según su README. Desde `components/IoARRInterface`, ejecuta cada par de comandos en una ventana de PowerShell distinta. Si una API se detiene, la consola sigue disponible e indica que la sonda correspondiente está desconectada.

```powershell
Set-Location ../IoARRHost
docker compose up

Set-Location ../IoARRIoT
docker compose -f docker-compose.yml -f docker-compose.dev.yml up management-console

Set-Location ../IoARRData
docker compose up core gps sensor
```

## Configuración de las API

Por defecto, el servidor de desarrollo de Vite redirige estas rutas.

```text
/ioarrhost       -> http://127.0.0.1:8000
/ioarriot        -> http://127.0.0.1:8090
/ioarrdata/core  -> http://127.0.0.1:7000
/ioarrdata/gps   -> http://127.0.0.1:7001
/ioarrdata/sensor -> http://127.0.0.1:7002
```

Crea `.env.local` solo si los servicios se ejecutan en otro lugar.

```bash
VITE_IOARRHOST_API_URL=/ioarrhost
VITE_IOARRIOT_API_URL=/ioarriot
VITE_IOARRDATA_API_URL=/ioarrdata/core
VITE_IOARRDATA_CORE_API_URL=/ioarrdata/core
VITE_IOARRDATA_GPS_API_URL=/ioarrdata/gps
VITE_IOARRDATA_SENSOR_API_URL=/ioarrdata/sensor

IOARRHOST_PROXY_TARGET=http://127.0.0.1:8000
IOARRIOT_PROXY_TARGET=http://127.0.0.1:8090
IOARRDATA_CORE_PROXY_TARGET=http://127.0.0.1:7000
IOARRDATA_GPS_PROXY_TARGET=http://127.0.0.1:7001
IOARRDATA_SENSOR_PROXY_TARGET=http://127.0.0.1:7002
```

Valores predeterminados · [`src/config/moduleRegistry.ts`](src/config/moduleRegistry.ts) · [`vite.config.ts`](vite.config.ts)

Las peticiones autenticadas utilizan la sesión del operador en el mismo origen. En producción, oauth2-proxy y APISIX convierten la sesión HttpOnly en un token Bearer. IoARRHost, IoARRIoT y los tres servicios de IoARRData lo validan antes de comprobar los roles. **Nunca guardes tokens en `VITE_*`.** Vite incluye esos valores en el código público.

Basic Auth de Nginx protege una URL de preproducción sin proporcionar identidad OIDC ni roles de módulo. En un VPS que solo usa Basic Auth funcionan las sondas públicas, pero las aplicaciones, los conjuntos de datos, los metadatos científicos, los eventos e IAM devuelven `401`. Configura [OIDC y oauth2-proxy](../../docs/es/03-access.md) antes de permitir cambios externos. Nunca compartas un token de administrador entre navegadores.

## Funciones disponibles

### Navegación y dispositivos

La página de inicio muestra IoARRHost, IoARRIoT e IoARRData. El menú lateral abre espacios de trabajo que se pueden compartir mediante `#/modules/{module}/{area}`. Recargar, avanzar o retroceder conserva la selección. La consola comprueba las cinco API e identifica los estados de carga, resultados vacíos, solo lectura, sesión caducada y error de API.

IoARRIoT conserva el registro de dispositivos, aplica cambios de configuración condicionales y pide confirmación antes de la retirada. El servidor gestiona la búsqueda y la paginación limitada en `/ioarriot/api/devices`. Los cambios usan ETags fuertes de revisión.

### Aplicaciones, despliegues y rutas

Crea aplicaciones en IoARRHost. La edición de metadatos y la publicación de versiones usan el ETag fuerte que aparece en pantalla. Ante un `412`, el formulario conserva los datos hasta que recargues y revises la versión actual. La publicación fija los metadatos. El despliegue requiere otra petición con la versión y el entorno.

Desplegar, configurar, escalar, iniciar, detener, reiniciar y retirar un despliegue requiere ETags fuertes y claves de idempotencia únicas. La consola separa el estado deseado del observado y consulta las operaciones en cola hasta que la reconciliación confirme el resultado.

Cada componente muestra su estado, políticas de escalado y extractos limitados de los registros. Configura variables de entorno no sensibles y referencias lógicas que resuelve el servidor. El navegador nunca recoge secretos, rutas del almacén, nombres de Secrets de Kubernetes ni tokens Bearer.

Los metadatos de ruta son de solo lectura. Previsualiza la ruta de APISIX con `dry_run` y confirma la publicación con el ETag fuerte de la vista previa en `If-Match`. Se rechazan vistas modificadas o de otro módulo. Los módulos desactivados bloquean ambas acciones.

### Conjuntos de datos y observaciones científicas

En el espacio de IoARRData, el personal gestiona el catálogo de IoARRHost y las listas de acceso mediante `/ioarrhost/api/hosting/dataset-principals/`. Puede crear, editar y confirmar eliminaciones. Editar y eliminar exige el ETag mostrado en `If-Match`. Solo los superusuarios de IoARRHost pueden registrar el emisor y el sujeto OIDC. El formulario nunca solicita credenciales, secretos de cliente, claves de API ni tokens.

Las listas solo regulan la visibilidad en el catálogo de IoARRHost. IoARRData comprueba por separado el acceso del personal y los administradores a los eventos de todo el servicio, sin distinción por conjunto ni fila.

- **Experimentos** — El personal puede crear, leer, editar y eliminar experimentos asociados al UUID de un proyecto existente y a una lista validada de UUID de objetos observados.
- **Sensores** — El personal gestiona los metadatos de los sensores genéricos y GPS. Las mediciones, posiciones o relaciones con objetos observados impiden eliminarlos.
- **GPS / Sensor** — Las últimas 20 observaciones son de solo lectura. Con `summary=true`, la API omite `payload` y `metadata`.

### Límites y preparación para producción

La demostración simula métricas y flujos de trabajo. Las API proporcionan el estado real, dispositivos, aplicaciones, despliegues, rutas, conjuntos de datos, experimentos, sensores, GPS y permisos. Los dominios propios, cuotas por inquilino, mapas, importación y captura masivas, reglas de retención y enrutamiento, trazabilidad, pruebas de auditoría, facturación y soporte requieren API estables.

Las pruebas de desarrollo no bastan para autorizar el paso a producción. Cumple los [criterios de puesta en producción](../../docs/production-readiness.md), entre ellos la asignación de roles OIDC, TLS, secretos externos en la pasarela, bases persistentes con copias de seguridad, auditoría y límites de peticiones.
