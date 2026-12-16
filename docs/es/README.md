# IoARR · Guía de uso y formación

**Internet of Animal Raising Research**

[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-IoARR-006451)](https://smartappli.github.io/IoARR/es/) [![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![Architecture Smoke](https://github.com/Smartappli/IoARR/actions/workflows/architecture-smoke.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/architecture-smoke.yml) [![Security](https://github.com/Smartappli/IoARR/actions/workflows/security.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/security.yml) [![Production manifests](https://github.com/Smartappli/IoARR/actions/workflows/production-manifests.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/production-manifests.yml) [![Release images](https://github.com/Smartappli/IoARR/actions/workflows/release-images.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/release-images.yml)

[![PostgreSQL 19.0](https://img.shields.io/badge/PostgreSQL-19.0-336791)](../../compose.yaml) [![Kafka 4.4.0](https://img.shields.io/badge/Kafka-4.4.0-252F3E)](../../compose.yaml) [![APISIX 3.21.0](https://img.shields.io/badge/APISIX-3.21.0-D53742)](../../deploy/apisix-runtime/Dockerfile) [![Flink 2.2.2](https://img.shields.io/badge/Flink-2.2.2-B72860)](../../components/IoARRIoT/docker-compose.yml) [![RustFS 1.0.7](https://img.shields.io/badge/RustFS-1.0.7-007863)](../../components/IoARRIoT/docker-compose.yml) [![License AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-555E78)](../../LICENSE)

[Français](../fr/README.md) · [English](../en/README.md) · [Deutsch](../de/README.md) · [Nederlands](../nl/README.md) · **Español** · [Português](../pt/README.md)

[Laboratorio interactivo](../index.html#es/30-replay)

A las 9, la estación B17 envía su posición GPS y una temperatura de 21,5 °C. Se corta la conexión y B17 vuelve a enviar la posición. ¿Cuántas mediciones encontrarás en la base de datos, dos o tres? [Pruébalo en el navegador](../index.html#es/30-replay). Después podrás seguir esas mismas mediciones desde MQTT hasta PostgreSQL en tu equipo.

[GitHub Actions](https://github.com/Smartappli/IoARR/actions/workflows/components.yml?query=branch%3Amain) · Para leer sin conexión elige una ejecución correcta, descarga `IoARR-handbook`, extrae el ZIP y abre `index.html`.

## ¿Por dónde quieres empezar?

- **Conocer IoARR.** [Sigue una medición](01-architecture.md), [inicia los cuatro componentes](10-start.md) y [registra una estación](11-registry.md). La primera vez necesitarás algo más de tiempo para crear las imágenes.
- **Comprobar los datos.** [Envía dos mediciones](12-events.md), repite una e [investiga por qué se rechazó el mensaje de una cámara](21-streaming.md).
- **Prepararte para una incidencia.** [Revisa los recursos de Kubernetes en local](15-render.md), [consulta las alertas](43-alerts.md) y [decide cuándo reanudar las escrituras](22-recovery.md). Los ejercicios usan datos ficticios.

Los enlaces de idioma de cada página abren la misma lección. Ejecuta los bloques Bash desde la raíz del repositorio salvo que se indique otra cosa. Las duraciones son orientativas y excluyen las descargas.

## Manual

- [¿Qué recorrido sigue una lectura de temperatura?](01-architecture.md)
- [Identidad, validación y persistencia](02-contracts.md)
- [Acceso, rutas y aislamiento](03-access.md)
- [Supervisar del navegador a PostgreSQL](04-operations.md)
- [Preparar una decisión de puesta en servicio](05-production.md)
- [Usar la consola del operador](06-interface.md)

## Tutoriales guiados

- [Primera sesión local](10-start.md)
- [Registrar un dispositivo sin perder cambios](11-registry.md)
- [Publicar una posición y una temperatura](12-events.md)
- [Recuperar una versión anterior de un objeto](13-rustfs.md)
- [Seguir un trabajo de Flink hasta el almacenamiento](14-stream.md)
- [Inspeccionar Kubernetes sin desplegar](15-render.md)
- [Integrar una fuente GPS por HTTP](16-http.md)

## Talleres en equipo

- [Taller · Validar una estación de campo](20-field.md)
- [Taller · Investigar una cámara sin datos](21-streaming.md)
- [Taller · Decidir cuándo reanudar el servicio](22-recovery.md)

## Prácticas resueltas

- [Práctica 1 · ¿Cuántas mediciones?](30-replay.md)
- [Práctica 2 · Diagnosticar un conflicto](31-revisions.md)
- [Práctica 3 · Recuperar una versión](32-storage.md)
- [Práctica 4 · Calcular un presupuesto de errores](33-budget.md)
- [Práctica 5 · Medir la frescura de datos](34-lag.md)
- [Práctica 6 · Elegir un punto de recuperación](35-release.md)

## Referencia

- [Parámetros, versiones y comandos](40-config.md)
- [Copia y recuperación](41-recovery.md)
- [Diagnóstico por síntoma](42-troubleshooting.md)
- [Responder a las 25 alertas de Kubernetes](43-alerts.md)

## Fuentes técnicas

[IoARRIoT](../../components/IoARRIoT/README.es.md) · [IoARRHost](../../components/IoARRHost/README.es.md) · [IoARRData](../../components/IoARRData/README.es.md) · [IoARRInterface](../../components/IoARRInterface/README.es.md) · [Kubernetes](../../deploy/kubernetes/README.md)
