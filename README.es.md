# IoARR · Internet of Animal Raising Research

[English](README.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Nederlands](README.nl.md) · **Español** · [Português](README.pt.md)

[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-IoARR-006451)](https://smartappli.github.io/IoARR/) [![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![Architecture Smoke](https://github.com/Smartappli/IoARR/actions/workflows/architecture-smoke.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/architecture-smoke.yml) [![Security](https://github.com/Smartappli/IoARR/actions/workflows/security.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/security.yml) [![Production manifests](https://github.com/Smartappli/IoARR/actions/workflows/production-manifests.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/production-manifests.yml) [![Release images](https://github.com/Smartappli/IoARR/actions/workflows/release-images.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/release-images.yml)

[![PostgreSQL 19.0](https://img.shields.io/badge/PostgreSQL-19.0-336791)](compose.yaml) [![Kafka 4.4.0](https://img.shields.io/badge/Kafka-4.4.0-252F3E)](compose.yaml) [![APISIX 3.21.0](https://img.shields.io/badge/APISIX-3.21.0-D53742)](deploy/apisix-runtime/Dockerfile) [![Flink 2.2.2](https://img.shields.io/badge/Flink-2.2.2-B72860)](components/IoARRIoT/docker-compose.yml) [![RustFS 1.0.7](https://img.shields.io/badge/RustFS-1.0.7-007863)](components/IoARRIoT/docker-compose.yml) [![License AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-555E78)](LICENSE)

Con IoARR, los equipos de investigación ganadera pueden seguir una medición desde el campo hasta la base de datos. [IoARRIoT](components/IoARRIoT/README.es.md) recibe los mensajes MQTT y [IoARRData](components/IoARRData/README.es.md) guarda las mediciones. Abre [IoARRInterface](components/IoARRInterface/README.es.md) para consultar la ficha de un dispositivo o los módulos del catálogo de [IoARRHost](components/IoARRHost/README.es.md).

Una estación de seguimiento envía su posición y una temperatura de **21,5 °C**. Al recuperar la conexión, vuelve a enviar la misma posición. **¿Cuántas mediciones debería almacenar PostgreSQL?** [Prueba la primera práctica](https://smartappli.github.io/IoARR/lab.html#es/30-replay) o [publica los mensajes en un entorno local](docs/es/12-events.md).

## Empezar en el navegador

El [manual en línea](https://smartappli.github.io/IoARR/es/) incluye siete tutoriales, tres talleres de una hora y seis [prácticas interactivas](https://smartappli.github.io/IoARR/lab.html#es/30-replay). Los 18 casos ofrecen corrección inmediata. Puedes cambiar de idioma sin perder las respuestas. Descarga tu cuaderno en formato Markdown antes de recargar la página o cerrar la pestaña.

| Manual en línea | Prácticas interactivas | Tutorial | Taller | Markdown |
| --- | --- | --- | --- | --- |
| [English](https://smartappli.github.io/IoARR/en/) | [Interactive labs](https://smartappli.github.io/IoARR/lab.html#en/30-replay) | [First visit](docs/en/10-start.md) | [Field workshop](docs/en/20-field.md) | [EN](docs/en/README.md) |
| [Français](https://smartappli.github.io/IoARR/fr/) | [TP interactifs](https://smartappli.github.io/IoARR/lab.html#fr/30-replay) | [Première visite](docs/fr/10-start.md) | [Atelier terrain](docs/fr/20-field.md) | [FR](docs/fr/README.md) |
| [Deutsch](https://smartappli.github.io/IoARR/de/) | [Interaktive Übungen](https://smartappli.github.io/IoARR/lab.html#de/30-replay) | [Einstieg](docs/de/10-start.md) | [Feldworkshop](docs/de/20-field.md) | [DE](docs/de/README.md) |
| [Nederlands](https://smartappli.github.io/IoARR/nl/) | [Interactieve practica](https://smartappli.github.io/IoARR/lab.html#nl/30-replay) | [Eerste bezoek](docs/nl/10-start.md) | [Veldworkshop](docs/nl/20-field.md) | [NL](docs/nl/README.md) |
| [Español](https://smartappli.github.io/IoARR/es/) | [Prácticas interactivas](https://smartappli.github.io/IoARR/lab.html#es/30-replay) | [Primera visita](docs/es/10-start.md) | [Taller de campo](docs/es/20-field.md) | [ES](docs/es/README.md) |
| [Português](https://smartappli.github.io/IoARR/pt/) | [Exercícios interativos](https://smartappli.github.io/IoARR/lab.html#pt/30-replay) | [Primeira visita](docs/pt/10-start.md) | [Workshop de campo](docs/pt/20-field.md) | [PT](docs/pt/README.md) |

### Trabajar sin conexión

Abre la última ejecución correcta de [Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml?query=branch%3Amain) y descarga el artefacto `IoARR-handbook`. Descomprime todo el archivo y abre `index.html`. El paquete contiene las seis versiones lingüísticas, los diagramas y las prácticas. Es posible que GitHub te pida iniciar sesión para descargarlo.

Si ya tienes una copia local del repositorio, abre [`docs/index.html`](docs/index.html#es/30-replay) en el navegador. También puedes leer las [fichas de ejercicios](docs/es/README.md) sin JavaScript.

## Elegir un entorno

```mermaid
flowchart LR
  D["Estación B17"] --> M[VerneMQ] --> B[IoARRIoT]
  B --> K[Kafka] --> C[IoARRData] --> P[(PostgreSQL 19)]
  O["Operador"] --> G[APISIX]
  G --> U[IoARRInterface]
  G --> H[IoARRHost]
  G --> R["Registro de IoARRIoT"]
  G --> C
```

| Objetivo | Entorno y resultado esperado |
| --- | --- |
| [Seguir una medición](docs/es/10-start.md) | **A · Entorno compacto** en [compose.yaml](compose.yaml). Accede a los cuatro componentes a través de APISIX y comprueba que los servicios GPS y Sensor guardan las mediciones. |
| [Procesar un flujo de datos](docs/es/14-stream.md) | **B · IoARRIoT** en [components/IoARRIoT](components/IoARRIoT/README.es.md). Sigue los eventos de Kafka, examina los mensajes rechazados y comprueba los puntos de control de Flink en [RustFS](docs/es/13-rustfs.md). |
| [Evaluar el entorno de producción](docs/es/15-render.md) | **C · Kubernetes** en [deploy/kubernetes](deploy/kubernetes/README.md). Genera los manifiestos, revisa los límites de la red y documenta los resultados de las pruebas de recuperación. |

## Iniciar el entorno compacto en local

Ejecuta estos comandos desde la raíz del repositorio con Bash, Docker Compose v2 o posterior, Python 3.12 o posterior, PyYAML, Make y OpenSSL. Sigue la [guía de instalación](docs/es/10-start.md) para preparar Python. El script de inicio conserva el archivo `.env` si ya existe.

```bash
test -f .env || make bootstrap
make config
make validate
make up
make ps
make smoke
```

Abre la [consola local](http://127.0.0.1:8080/). El parámetro `IOARR_HTTP_PORT` de `.env` define el puerto. La prueba comprueba las revisiones del dispositivo, el rechazo de escrituras desactualizadas, la lectura autorizada de mediciones y el reenvío de un evento GPS. La última línea debe contener `IoARR end-to-end smoke test passed`.

```bash
make logs
# Ctrl+C
make down
```

Los volúmenes se conservan al detener los servicios. Usa el entorno compacto para el desarrollo. El entorno privado de Kubernetes está reservado a los operadores de una misma organización y debe cumplir los [criterios de puesta en producción](docs/production-readiness.md). La imagen de TimescaleDB del entorno B utiliza una versión de desarrollo para PostgreSQL 19.

## Más información

- [Manual, tutoriales, talleres y procedimientos operativos](docs/README.md)
- [Contratos y responsabilidades](docs/architecture.md) · [Origen de los componentes](sources.lock.json) · [Verificación de versiones](docs/supply-chain.md)
- [Supervisión](docs/es/04-operations.md) · [Recuperación](docs/es/41-recovery.md) · [Resolución de problemas](docs/es/42-troubleshooting.md)
- [Actualización de un VPS de desarrollo](deploy/vps/README.md)

El repositorio y sus cuatro componentes se distribuyen bajo la licencia [AGPL-3.0](LICENSE). Las dependencias de terceros conservan sus propias licencias.
