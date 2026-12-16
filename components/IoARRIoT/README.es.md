# IoARRIoT

[English](README.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Nederlands](README.nl.md) · **Español** · [Português](README.pt.md)

[![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![GitHub Pages](https://img.shields.io/badge/docs-IoARR-006451)](https://smartappli.github.io/IoARR/)

[IoARR](../../README.es.md) · [Manual](https://smartappli.github.io/IoARR/es/) · [Prácticas interactivas](https://smartappli.github.io/IoARR/lab.html#es/34-lag)

Una estación envía la temperatura, un localizador GPS comunica su posición y una cámara anuncia una nueva grabación. IoARRIoT comprueba que cada mensaje siga su esquema y procesa el flujo de datos. También programa tareas y guarda los registros que permiten rastrear cada conjunto de datos hasta sus fuentes. Los ejemplos abarcan la investigación ganadera, la agricultura de precisión y el IoT industrial.

## Por qué elegir IoARRIoT

Antes de ampliar el sistema, comprueba que una fuente de campo y un contrato de eventos produzcan un resultado reproducible para tomar una decisión. Los pilotos pueden abordar telemetría animal, decodificación WildFi, agricultura de precisión, seguridad industrial, publicación de datos científicos, intercambio de datos en la UE, alojamiento gestionado e integración de dispositivos o plataformas.

## Primeros pasos

1. [Catálogo de casos de uso](docs/community/use-case-catalog.md) — valorar la idoneidad.
2. [Comparación de arquitecturas](docs/community/architecture-comparison-guide.md) — comparar alternativas.
3. [Evaluación rápida](docs/community/quick-evaluation-path.md) — capturar el primer evento en Kafka.
4. [Material para el promotor interno](docs/community/internal-champion-kit.md) — presentar la propuesta al equipo.
5. [Guía del proyecto piloto](docs/community/demo-pilot-playbook.md) — planificar una prueba de 30 días.
6. [Ficha de validación del piloto](docs/community/validation-scorecard.md) — evaluar los resultados.
7. [Material de lanzamiento público](docs/community/public-launch-kit.md) — publicar resultados, experiencias o notas de integración aprobados.

## Alcance de la plataforma

| Área | Función | Componentes principales |
| --- | --- | --- |
| Ingesta | Recepción segura por MQTT y enrutamiento a Kafka | VerneMQ, MQTT → Kafka (Rust) |
| Eventos | Transporte persistente y gestión de esquemas | Kafka KRaft, Apicurio Registry |
| Almacenamiento de objetos | Archivos multimedia originales y derivados | RustFS S3 local, S3 gestionado en producción |
| Procesamiento | Flujos, extracción de características, reproducción y carga histórica | Flink Kubernetes Operator, Beam, Airflow |
| SQL | Estado operativo y reutilización de conexiones | TimescaleDB, Patroni, HAProxy, PgBouncer |
| Operación | Supervisión, control y pruebas de cumplimiento | Prometheus, Grafana, Management Console |

## Sitio web y adopción

- [Sitio web público](https://smartappli.io/)
- [Repositorio del sitio web](https://github.com/Smartappli/DEALWebsite)
- [Guía de adopción](docs/community/adoption-playbook.md)
- [Difusión de la arquitectura](docs/community/architecture-popularity-playbook.md)
- [Plan para conseguir estrellas en GitHub](docs/community/github-star-growth-plan.md)
- [Catálogo de casos de uso](docs/community/use-case-catalog.md)
- [Evaluación rápida](docs/community/quick-evaluation-path.md)
- [Comparación de arquitecturas](docs/community/architecture-comparison-guide.md)
- [Material para el promotor interno](docs/community/internal-champion-kit.md)
- [Material de lanzamiento público](docs/community/public-launch-kit.md)
- [Primer debate en GitHub](docs/community/first-github-discussion.md)
- [Etapas de adopción](docs/community/adoption-funnel.md)
- [Creación de la comunidad de usuarios](docs/community/user-community-launch-plan.md)
- [Guía de iniciación](docs/community/user-onboarding-guide.md)
- [Encuentros de la comunidad](docs/community/community-rituals.md)
- [Seguimiento de comentarios](docs/community/user-feedback-loop.md)
- [Guía de la comunidad de desarrollo](docs/community/developer-community-playbook.md)
- [Primeras contribuciones](docs/community/contributor-onboarding.md)
- [Gobernanza de la comunidad](docs/community/community-governance.md)
- [Temas para iniciar debates](docs/community/seed-discussions.md)
- [Guía del proyecto piloto](docs/community/demo-pilot-playbook.md)
- [Guía para socios de integración](docs/community/integration-partner-guide.md)
- [Ficha de validación del piloto](docs/community/validation-scorecard.md)
- [Plantilla de experiencias de adopción](docs/community/adopter-story-template.md)
- [Debates de la comunidad](https://github.com/Smartappli/IoARR/discussions)
- [Hoja de ruta](ROADMAP.md)
- [Política de asistencia](SUPPORT.md)
- [Referencias públicas](ADOPTERS.md)

Ejecuta la prueba local antes del piloto de 30 días. Elige una fuente y un resultado y después aplica las protecciones de producción. Usa GitHub Discussions para preguntas, las incidencias para errores confirmados o cambios concretos y la plantilla para las conclusiones del piloto. Convierte las preguntas frecuentes en documentación o pruebas.

## Arquitectura

```mermaid
flowchart LR
  Device["Dispositivos IoT"] --> MQTT["Bróker MQTT"]
  Media["Productores multimedia"] --> S3["Almacenamiento compatible con S3"]
  MQTT --> Bridge["Puente MQTT-Kafka"]
  Bridge --> Kafka[(Kafka)]
  S3 --> Kafka
  Registry[Apicurio Registry] -. "Gestión de esquemas" .-> Kafka
  Kafka --> Flink["Tarea gestionada por Flink Operator"]
  Flink --> Derived[(features.events / state.latest)]
  Kafka --> Beam["Flujos de Beam"]
  Airflow["Orquestación con Airflow"] --> S3
  Airflow --> Kafka
  Kafka --> State[("TimescaleDB y almacenamiento posterior")]
  Prometheus[Prometheus] --> Grafana[Grafana]
  Console["Consola de gestión"] --> Airflow
  Console --> Registry
  Console --> Flink
```

### Principios de arquitectura en producción

- Kubernetes es el destino principal de producción. Docker Swarm admite despliegues sencillos y pruebas básicas.
- Externaliza los servicios con estado salvo que los gestione un operador específico.
- Kafka `SASL_SSL`, MQTT TLS, S3 TLS, conexiones privadas a PostgreSQL y Redis.
- Kubernetes — políticas de red que deniegan por defecto, Pod Security `restricted`, etiquetas inmutables, sondas de disponibilidad y actividad, HPA, PDB, distribución por topología.
- Inyecta los secretos con un gestor, External Secrets Operator o un mecanismo externo equivalente.
- Flink gestiona el estado en producción. El normalizador sin estado de Rust se selecciona explícitamente.
- Las imágenes de producción se firman sin claves persistentes. Una política opcional de admisión verifica la identidad del flujo protegido.

## Estructura del repositorio

| Directorio | Contenido |
| --- | --- |
| [`.github/workflows/`](.github/workflows/) | CI, análisis, compilación y validación del despliegue |
| [`airflow/dags/`](airflow/dags/) | DAG de Airflow |
| [`apicurio/bootstrap/`](apicurio/bootstrap/) | Esquemas iniciales del registro |
| [`ioarriot_contracts/`](ioarriot_contracts/) | Funciones Python para pruebas y flujos de eventos |
| [`deploy/kubernetes/base/`](deploy/kubernetes/base/) | Manifiestos base de Kubernetes |
| [`deploy/kubernetes/processing/`](deploy/kubernetes/processing/) | Flink o Rust, excluyentes |
| [`deploy/kubernetes/overlays/production/`](deploy/kubernetes/overlays/production/) | Personalización de producción con Kustomize |
| [`deploy/swarm/`](deploy/swarm/) | Entorno de Swarm y pruebas básicas |
| [`docs/`](docs/) | Arquitectura, cumplimiento y procedimientos |
| [`flink/jobs/`](flink/jobs/) | Procesamiento de flujos con PyFlink |
| [`management-console/`](management-console/) | Consola interna |
| [`mqtt-kafka-bridge/`](mqtt-kafka-bridge/) | Puente de MQTT a Kafka en Rust |
| [`stream-normalizer/`](stream-normalizer/) | Normalizador ligero en Rust entre temas Kafka |
| [`ioarriot-event-contracts/`](ioarriot-event-contracts/) | Contratos y validadores compartidos en Rust |
| [`wildfi-decoder-runner/`](wildfi-decoder-runner/) | Lanzador Rust para el decodificador Java de WildFi |
| [`pipelines/`](pipelines/) | Reproducción y carga histórica |
| [`scripts/`](scripts/) | Preparación y pruebas básicas |
| [`tests/`](tests/) | Pruebas unitarias, de integración y de despliegue |
| [`wildfi-decoder/`](wildfi-decoder/) | Imagen de decodificación binaria sin conexión |

## Temas de eventos

| Tema | Función |
| --- | --- |
| `raw.sensor` | Telemetría y mediciones WildFi decodificadas |
| `raw.gps` | GPS / GNSS |
| `raw.image2d.meta`, `raw.image3d.meta` | Metadatos de imágenes 2D y 3D |
| `raw.video2d.meta`, `raw.video3d.meta` | Metadatos de vídeos 2D y 3D |
| `media.object.events` | Avisos del almacenamiento de objetos |
| `features.events` | Características derivadas |
| `state.latest` | Último estado tras la compactación |
| `dlq.events` | Eventos inválidos o sin ruta |

Temas de gobernanza, seguridad, resiliencia y cumplimiento (Data Act, DGA) — [`docker-compose.yml`](docker-compose.yml), [`apicurio/bootstrap/`](apicurio/bootstrap/), [procedimiento](docs/runbooks/security-resilience-compliance.md).

Temas e identidades de producción independientes del proveedor — [`deploy/kafka/topics.yaml`](deploy/kafka/topics.yaml).

## Desarrollo local

### Requisitos

- Docker Engine + Compose v2
- Python 3.12+ (`uv`) — pruebas locales y herramientas reproducibles
- Rust — pruebas nativas del puente MQTT-Kafka
- `kubectl` — generar los manifiestos de Kubernetes

### Configurar secretos locales

Trabaja en `components/IoARRIoT`. Copia la plantilla solo si falta `.env`.

```bash
test -f .env || cp .env.example .env
mkdir -p secrets
```

Completa los archivos indicados en los procedimientos y `.env.example`. Nunca subas secretos a Git. Las exclusiones se definen en `.gitignore`, `.dockerignore` (`.env`, `secrets/`).

### Iniciar el entorno de desarrollo

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml up -d --build
```

Para procesar datos entre temas de Kafka sin estado, elige el perfil del normalizador Rust como alternativa a la tarea mínima de PyFlink. Ejecuta ambos sobre `features.events` y `state.latest` solo para compararlos deliberadamente.

```bash
docker compose --profile rust-normalizer -f docker-compose.yml up -d --build stream-normalizer
```

| Servicio | Dirección de desarrollo |
|---|---|
| Airflow | `http://localhost:8088` |
| Flink | `http://localhost:8081` |
| Apicurio Registry | `http://localhost:8082/apis/registry/v3` |
| Management Console | `http://localhost:8090` |
| Grafana | `http://localhost:3000` |
| Prometheus | `http://localhost:9090` |
| RustFS S3 | `http://127.0.0.1:9000` |
| RustFS Console | `http://127.0.0.1:9001` |

### Almacenamiento local de objetos

En `.env`, genera valores distintos para `RUSTFS_ACCESS_KEY` y `RUSTFS_SECRET_KEY` ejecutando `openssl rand -hex 16` dos veces. Compose monta las claves como secretos para RustFS, la inicialización de los contenedores S3 y Flink. Airflow y Beam las leen de las variables de entorno del SDK de AWS.

Cuatro nodos RustFS tienen volúmenes Docker independientes en un servidor. HAProxy dirige las peticiones S3 por ruta a los nodos disponibles. En desarrollo, la API y la primera consola escuchan en la interfaz local de bucle invertido. Kubernetes y Swarm usan S3 externo.

- S3 — `http://rustfs:9000` (`us-east-1`)
- Caddy — `https://storage.<STORAGE_BASE_DOMAIN>` (ECDSA P-384 para los nuevos certificados)
- Prometheus → HAProxy — `rustfs:8405/metrics`
- **RustFS S3 Storage** — disponibilidad de nodos y tráfico S3

`rustfs-init` crea seis contenedores multimedia con versiones, además de `flink-checkpoints`, `flink-savepoints`.

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml up -d --wait rustfs
docker compose -f docker-compose.yml -f docker-compose.dev.yml run --rm --no-deps rustfs-init
```

`bash scripts/smoke-rustfs.sh` comprueba la inicialización y recupera dos versiones de un objeto en un proyecto Compose aislado que elimina al terminar.

### Clúster local de bases de datos

Los tres nodos Patroni usan PostgreSQL 19.0 + PostGIS 3.7. TimescaleDB 2.33.0-dev — [commit fijado de main](https://github.com/timescale/timescaledb/commit/dc8715d7935b10f9dd552bc48757a0d93b2113e6).

Esta compilación de desarrollo se utiliza a la espera del soporte oficial de PostgreSQL 19. El Dockerfile verifica la suma SHA-256 del archivo fuente. Actualiza el commit y la suma a la vez.

Debezium publica `public` y `_timescaledb_internal`. Captura las tablas de aplicación de `public` y transmite las escrituras posteriores desde los fragmentos a `appdb.public.<hypertable>`. Debezium 3.6.4 consulta columnas eliminadas en TimescaleDB 2.29. La imagen local de Connect recompila el lector para `timescaledb_information.chunks`.

```bash
docker compose up -d --build --wait haproxy
docker compose exec -T pg1 patronictl -c /home/postgres/postgres.yml list
docker compose exec -T pg1 psql -U postgres -d appdb -c 'SELECT version()' -c '\dx'
```

### Flink

Tras cambiar las dependencias, ejecuta `docker compose build flink-jobmanager`. La imagen incluye PyFlink 2.2.2, el conector de Kafka, un serializador JVM para claves de entidad y valores JSON de `state.latest` y el exportador de Prometheus. Activa solo el sistema de archivos S3 en `ENABLE_BUILT_IN_PLUGINS`.

### Prueba de extremo a extremo

```bash
bash scripts/smoke-e2e.sh
```

La prueba inicia los servicios principales, envía la tarea mínima de Flink, publica muestras MQTT, comprueba los temas Kafka y los artefactos de Apicurio y recoge diagnósticos si falla.

## Despliegue en producción

### Kubernetes

[`deploy/kubernetes/overlays/production`](deploy/kubernetes/overlays/production/)

1. Sustituye cada etiqueta `sha-REPLACE_WITH_RELEASE_SHA` por la etiqueta SHA inmutable de la versión.
2. Sustituye las direcciones de ejemplo en `runtime-config.production.example.env`.
3. Proporciona `ioarriot-secrets` mediante un gestor de secretos o External Secrets Operator.
4. Limita `ipBlock` de NetworkPolicy a los CIDR privados de las dependencias reales.
5. Comprueba que esté instalado metrics-server u otro proveedor de métricas para HPA.

```bash
kubectl kustomize deploy/kubernetes/overlays/production >/tmp/ioarriot-production.yaml
```

Tras generar los manifiestos en local, aplícalos mediante GitOps o la cadena de despliegue una vez sustituidos los marcadores.

### Docker Swarm

[`deploy/swarm/ioarriot-stack.yml`](deploy/swarm/ioarriot-stack.yml) requiere servicios externos (Kafka, MQTT, S3, PostgreSQL, Redis). Crea primero los [secretos de Swarm](deploy/swarm/README.md).

```bash
docker stack config -c deploy/swarm/ioarriot-stack.yml
docker stack deploy -c deploy/swarm/ioarriot-stack.yml ioarriot
```

## Seguridad en ejecución

- Kafka `SASL_SSL` + SCRAM, MQTT TLS (puerto predeterminado `8883`).
- Exige un token Bearer en la consola para `/api/*` y cada escritura.
- Aplica Pod Security `restricted` en los espacios de producción y pruebas CI. Deniega el tráfico por defecto.
- Rechaza etiquetas mutables y marcadores en CI. Configura recursos y sondas, retira capacidades de Linux y desactiva el montaje automático de tokens de cuentas de servicio.

### Entrega y duplicados

La entrega se realiza al menos una vez. El puente Rust confirma MQTT QoS 1 tras recibir la confirmación de Kafka. El normalizador confirma las posiciones de origen tras el acuse de ambos registros derivados. Los productores idempotentes evitan duplicados por reintentos internos. Los consumidores deben tratar los duplicados si el proceso se interrumpe entre la entrega y el acuse al origen.

Incluye un identificador de origen estable (`event_id`, `message_id`, `measurement_id`, `sequence`, `counter`).

El puente genera un hash de 64 caracteres que se mantiene en cada reenvío. Sin identificador, cada entrega obtiene uno nuevo. Esto permite duplicados, pero conserva las mediciones reales repetidas con el mismo contenido.

### `/metrics`

El puente informa de disponibilidad, entregas MQTT, transferencias persistentes, registros DLQ, errores de bucle y latencia de confirmación de Kafka. La disponibilidad exige SUBACK con QoS 1 para cada suscripción y una consulta correcta de metadatos de Kafka. Un rechazo por ACL o una reducción de QoS hace fallar el bucle.

- Kafka — consulta cada 15 s con límite de 5 s incluso sin tráfico.
- Entrada en cola ≤ 5 s · entrega al bróker ≤ 30 s.
- `received_total` cuenta reenvíos y se pone a cero al reiniciar. La proporción de contadores no mide eventos únicos en 30 días.
- IoARR Kubernetes — `PodMonitor` · [Límites de medición](../../docs/slo.md).

## Pruebas y controles de calidad

```bash
uv run python -m unittest discover -s tests/unit -p "test_*.py" -v
cargo fmt --check --all
cargo clippy --workspace --locked -- -D warnings
cargo test --workspace --locked
uv run python -m unittest -v tests/integration/test_platform_integration.py
uv run --with PyYAML python -m unittest -v tests/deployment/test_deployment_readiness.py
uv run python -m unittest -v tests/test_application_smoke.py
```

Los flujos del componente incluyen estas comprobaciones adicionales.

- Pre-commit — YAML, JSON, Ruff, Mypy, djLint.
- CodeQL, Bandit, OSSAR, OSV Scanner, SonarQube, envío de cobertura a Codacy.
- Compilación de imágenes con SBOM y certificados de procedencia.
- Generación de manifiestos y simulación en el servidor Kubernetes, generación y pruebas básicas en Swarm, despliegue del puente en kind.

## Operación y procedimientos

- [Operación](docs/runbooks/operations.md)
- [Copia de seguridad y restauración](docs/runbooks/backup-restore.md)
- [Refuerzo de seguridad](docs/runbooks/security-hardening.md)
- [Seguridad, resiliencia y cumplimiento](docs/runbooks/security-resilience-compliance.md)
- [Ingesta WildFi](docs/runbooks/wildfi-ingestion.md)
- [Reglamento de Gobernanza de Datos](docs/runbooks/data-governance-act.md)
- [Reglamento de Datos](docs/runbooks/data-act.md)
- [Catálogo de datos y plan de gestión](docs/runbooks/data-management-plan.md)
- [Exportación a Zenodo](docs/runbooks/zenodo-export.md)
- [Exportación a OpenAIRE](docs/runbooks/openaire-export.md)

La [wiki versionada](docs/wiki/) documenta la arquitectura de producción, el despliegue, la configuración, los procedimientos, el escalado y las comprobaciones de seguridad.

## Compatibilidad con WildFi

- MQTT — `$share/ingestors/wildfi/#`
- GPS / GNSS → `raw.gps`
- IMU, entorno, proximidad, movimiento, metadatos → `raw.sensor`
- `wildfi-decoder` — decodificación binaria sin conexión con un lanzador Rust y una versión fija del decodificador Java.

[WildFi](docs/runbooks/wildfi-ingestion.md) · [`wildfi-decoder-config.yaml`](deploy/kubernetes/overlays/production/wildfi-decoder-config.yaml) · [`wildfi-decoder-job.yaml`](deploy/kubernetes/overlays/production/wildfi-decoder-job.yaml)

## Cómo contribuir

Antes de abrir una solicitud de incorporación, consulta [CONTRIBUTING.md](CONTRIBUTING.md).

[Primeras contribuciones](docs/community/contributor-onboarding.md) · [Guía de la comunidad de desarrollo](docs/community/developer-community-playbook.md) · [Gobernanza de la comunidad](docs/community/community-governance.md)

1. Incluye pruebas y ejecuta las comprobaciones anteriores.
2. Si cambia el despliegue, genera los manifiestos de Kubernetes y Swarm sin marcadores para producción.
3. Actualiza el README, la wiki, los procedimientos y las guías cuando cambie el uso. Crea un commit específico y envíalo a GitHub.

[Código de conducta](CODE_OF_CONDUCT.md) · [Comunicar problemas de seguridad en privado](SECURITY.md)

## Licencia

[LICENSE](LICENSE)
