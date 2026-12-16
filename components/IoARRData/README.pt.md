# IoARRData

[English](README.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Nederlands](README.nl.md) · [Español](README.es.md) · **Português**

[![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![GitHub Pages](https://img.shields.io/badge/docs-IoARR-006451)](https://smartappli.github.io/IoARR/)

[IoARR](../../README.pt.md) · [Manual](https://smartappli.github.io/IoARR/pt/) · [Exercícios interativos](https://smartappli.github.io/IoARR/lab.html#pt/30-replay)

Onde procurar uma medição em falta? O tipo de dado indica o serviço a consultar. O IoARRData reúne três serviços Django independentes, cada um com a sua própria base de dados PostgreSQL no Docker. A tabela indica a porta local de cada serviço.

| Camada | Porta local | PostgreSQL | Dados |
| --- | ---: | --- | --- |
| `core_layer` | `7000` | `core-db` | Projetos, membros, objetos observados e experiências |
| `gps_layer` | `7001` | `gps-db` | Sensores GPS, leituras em bruto, posições processadas e eventos WildFi (`raw.gps`) |
| `sensor_layer` | `7002` | `sensor-db` | Sensores genéricos, medições e eventos WildFi (`raw.sensor`) |

## Arquitetura

As camadas GPS e Sensor referenciam os objetos observados através do UUID `observed_object_id` gerido pelo Core, sem chaves estrangeiras entre bases de dados. O [IoARRHost](../IoARRHost/README.pt.md) publica as rotas através do APISIX.

Envie eventos WildFi por HTTP para `/api/ingest/wildfi/...` ou consuma o JSON do [IoARRIoT](../IoARRIoT/README.pt.md) diretamente com o comando Django `consume_ioarriot_kafka`. Ambas as vias utilizam a mesma lógica de ingestão idempotente.

| Kafka | Processo | Modelo Django |
| --- | --- | --- |
| `raw.gps` | `gps-ioarriot-consumer` | `gps_data.GPSFix` |
| `raw.sensor` | `sensor-ioarriot-consumer` | `sensor_data.DecodedSensorEvent` |

Ambas as tabelas guardam o conteúdo descodificado, os metadados de transporte e os seguintes campos.

- IoARRIoT — `device_id`, `timestamp`, `source`, `mqtt_topic`, `ingested_at`
- Idempotência — `event_id`, `payload_hash`

## Requisitos

- Python `>=3.14`
- Docker Engine + Docker Compose (PostgreSQL local)
- PowerShell

## Instalação local

Execute os comandos a partir de `components/IoARRData`.

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r core_layer\requirements.txt
.\.venv\Scripts\python.exe -m pip install -r gps_layer\requirements.txt
.\.venv\Scripts\python.exe -m pip install -r sensor_layer\requirements.txt
.\.venv\Scripts\python.exe -m pip install pytest pytest-django pytest-cov
```

[`pyproject.toml`](pyproject.toml) também indica as versões previstas. A instalação em modo editável exige configurar explicitamente o empacotamento das três camadas.

## Verificações locais

Com as dependências em `.venv`, o script compila o código, verifica o Django, deteta migrações em falta e executa os testes. O segundo comando limita as verificações ao GPS.

```powershell
.\scripts\validate.ps1
```

```powershell
.\scripts\validate.ps1 -Layer gps
```

Verificações manuais das três camadas

```powershell
.\.venv\Scripts\python.exe -m compileall -q core_layer gps_layer sensor_layer
cd core_layer; ..\.venv\Scripts\python.exe manage.py check; ..\.venv\Scripts\python.exe -m pytest . --ds=core.settings -q
cd ..\gps_layer; ..\.venv\Scripts\python.exe manage.py check; ..\.venv\Scripts\python.exe -m pytest . --ds=gps.settings -q
cd ..\sensor_layer; ..\.venv\Scripts\python.exe manage.py check; ..\.venv\Scripts\python.exe -m pytest . --ds=sensor.settings -q
cd ..
```

Aplique as migrações e crie um administrador local do Core. Adapte o diretório e as definições para `gps_layer` ou `sensor_layer`.

```powershell
cd core_layer
..\.venv\Scripts\python.exe manage.py migrate
..\.venv\Scripts\python.exe manage.py createsuperuser
cd ..
```

## Execução com PostgreSQL

Se `.env` ainda não existir, copie o modelo.

```powershell
Copy-Item .env.example .env
```

Defina as chaves do Django, as palavras-passe do PostgreSQL e `IOARRDATA_INGEST_TOKEN` antes de iniciar os serviços.

```powershell
docker compose up --build
```

### Estado e monitorização

- `GET http://localhost:7000/health/live/`
- `GET http://localhost:7000/health/ready/`
- `GET http://localhost:7000/metrics/`
- `GET http://localhost:7001/health/live/`
- `GET http://localhost:7001/health/ready/`
- `GET http://localhost:7001/metrics/`
- `GET http://localhost:7002/health/live/`
- `GET http://localhost:7002/health/ready/`
- `GET http://localhost:7002/metrics/`

### Gestão de dados científicos

- `GET/POST http://localhost:7000/api/experiments/` · `GET/PATCH/DELETE http://localhost:7000/api/experiments/{uuid}/`
  Associe uma experiência a um projeto do Core e a objetos observados existentes.
- `GET/POST http://localhost:7002/api/sensors/` · `GET/PATCH/DELETE http://localhost:7002/api/sensors/{uuid}/`
  Metadados de sensores genéricos (`code`, `vendor`, `model`).
- `GET/POST http://localhost:7001/api/gps-sensors/` · `GET/PATCH/DELETE http://localhost:7001/api/gps-sensors/{uuid}/`
  Metadados de sensores GPS (`code`, data de compra, frequência, fornecedor, modelo, cartão SIM e estado ativo).

Estas rotas exigem o estatuto staff do Django em desenvolvimento ou o grupo de administração OIDC em produção. A eliminação de um sensor com medições, posições ou objetos observados associados devolve `409 Conflict`. Os dados científicos nunca são eliminados em cascata.

### WildFi

- `GET http://localhost:7001/api/wildfi/gps/`
- `POST http://localhost:7001/api/ingest/wildfi/gps/`
- `POST http://localhost:7001/api/ingest/wildfi/gps/batch/`
- `GET http://localhost:7002/api/wildfi/sensor/`
- `POST http://localhost:7002/api/ingest/wildfi/sensor/`
- `POST http://localhost:7002/api/ingest/wildfi/sensor/batch/`

Defina `IOARRDATA_INGEST_TOKEN` para o Docker local e envie o token no cabeçalho `X-IOARRDATA-INGEST-TOKEN` durante a ingestão. O token não concede acesso de leitura ou administração.

A administração e as listas WildFi aceitam uma sessão DRF ou autenticação Basic para o pessoal local. A introspeção OIDC verifica a atividade do token Bearer, o emissor, o público, o sujeito estável e o grupo de administração sem criar um utilizador persistente. Forneça as credenciais do cliente através de um gestor de segredos.

- `IOARRDATA_OIDC_INTROSPECTION_URL`, `IOARRDATA_OIDC_ISSUER`, `IOARRDATA_OIDC_AUDIENCE`
- `IOARRDATA_OIDC_CLIENT_ID`, `IOARRDATA_OIDC_CLIENT_SECRET`
- `IOARRDATA_OIDC_GROUPS_CLAIM`, `IOARRDATA_OIDC_READ_GROUPS`, `IOARRDATA_OIDC_ADMIN_GROUPS`, `IOARRDATA_OIDC_TIMEOUT_SECONDS`

Os grupos de leitura e administração devem ser distintos e não estar vazios. O acesso de leitura é insuficiente para as rotas científicas. Uma configuração OIDC ausente ou incoerente bloqueia os pedidos Bearer.

### Kafka

Inicie os dois consumidores com o perfil do IoARRIoT.

```powershell
docker compose --profile ioarriot up --build
```

- `IOARRDATA_KAFKA_BOOTSTRAP_SERVERS` — valor predefinido `kafka1:9092,kafka2:9092,kafka3:9092`.
- `IOARRDATA_KAFKA_SECURITY_PROTOCOL=SASL_SSL` — Para clusters seguros, configure as credenciais SASL e os caminhos dos certificados de acordo com [`.env.example`](.env.example). Valores alternativos — IoARRIoT `KAFKA_*`.

No Kubernetes, cada processo expõe a porta interna `9100`.

- `/healthz` — apenas o processo.
- `/readyz` — consulta recente do Kafka bem-sucedida e base acessível.
- `/metrics` — resultados, erros de consulta, confirmação e base de dados, histogramas da duração da escrita e da idade no primeiro registo. Únicas etiquetas — `service`, `result`.
- Definições — `IOARRDATA_CONSUMER_METRICS_PORT`, `IOARRDATA_CONSUMER_STALE_AFTER_SECONDS`, `IOARRDATA_CONSUMER_DATABASE_CHECK_INTERVAL_SECONDS`.

Uma réplica sem partição pode manter-se pronta durante uma atualização gradual. O alerta de capacidade utiliza `ioarrdata_consumer_kafka_assigned` para detetar quando nenhuma réplica tem partições.

## Contratos de ingestão

### `raw.gps`

```json
{
  "event_id": "gps-event-1",
  "device_id": "wildfi-17",
  "timestamp": "2026-05-24T12:30:00Z",
  "source": "wildfi-mqtt",
  "mqtt_topic": "wildfi/wildfi-17/gps",
  "latitude": 50.6333,
  "longitude": 5.5667,
  "altitude_m": 121.5,
  "speed_m_s": 1.8,
  "heading_deg": 84.5,
  "payload": {
    "fix": 3,
    "hdop": 0.9
  }
}
```

### `raw.sensor`

```json
{
  "event_id": "sensor-event-1",
  "device_id": "wildfi-17",
  "timestamp": "2026-05-24T12:30:00Z",
  "source": "wildfi-mqtt",
  "mqtt_topic": "wildfi/wildfi-17/sensor",
  "payload": {
    "sensor_type": "temperature",
    "value": 18.5,
    "unit": "C"
  }
}
```

As rotas por lotes aceitam um vetor JSON ou `{"events": [...]}`.

| IoARRIoT | Campos guardados |
| --- | --- |
| `altitude_m`, `speed_m_s`, `heading_deg` | `altitude`, `speed`, `heading` |
| Nomes alternativos aceites | `alt`, `course`, `lat`, `lon`, `lng` |

Em `raw.sensor`, o IoARRData determina `sensor_type` pela seguinte ordem.

1. `sensor_type` (nível superior)
2. `payload.sensor_type`
3. `payload.type`
4. Sufixo conhecido de `mqtt_topic` (`imu`, `environment`, `proximity`, `movement`, `metadata`, …)
5. Inferência a partir das chaves do conteúdo

| HTTP | Significado |
| --- | --- |
| `201 Created` | Evento inserido |
| `200 OK` | Evento conhecido ou lote processado |
| `400 Bad Request` | Conteúdo inválido. `detail` identifica o campo quando possível. |
| `403 Forbidden` | Token de ingestão inválido |

O par `source` + `event_id` evita duplicados. Sem identificador, o serviço calcula um `payload_hash` estável a partir do conteúdo do evento.

A verificação prévia de produção exige para cada tópico `min.insync.replicas >= 2` e `unclean.leader.election.enable=false`. Limite a conta Kafka da tarefa à leitura de metadados e a `Describe`, `DescribeConfigs`. Não conceda permissões para publicar ou modificar tópicos.

## Leitura de eventos

O pessoal pode filtrar por dispositivo e intervalo de tempo. O [IoARRInterface](../IoARRInterface/README.pt.md) pede os 20 resultados mais recentes com `summary=true`.

```powershell
Invoke-RestMethod "http://localhost:7001/api/wildfi/gps/?device_id=wildfi-17&from=2026-05-24T12:00:00Z&to=2026-05-24T13:00:00Z&limit=20&summary=true"
Invoke-RestMethod "http://localhost:7002/api/wildfi/sensor/?device_id=wildfi-17&sensor_type=temperature&from=2026-05-24T12:00:00Z&to=2026-05-24T13:00:00Z&limit=20&summary=true"
```

- GPS — `id`, `device_id`, `observed_object_id`, `timestamp`, `latitude`, `longitude`
- Sensor — `id`, `device_id`, `observed_object_id`, `timestamp`, `sensor_type`

O servidor exclui do resumo o campo `payload`, os metadados de transporte e os restantes detalhes. Omita `summary=true` para obter o registo completo com as mesmas permissões.

## Limites da gestão

As API gerem associações de experiências e metadados dos sensores. Não disponibilizam mapas, importação ou recolha em massa nem definições de encaminhamento ou retenção. As listas de acesso no IoARRInterface só regulam a visibilidade do catálogo do IoARRHost. Não fornecem armazenamento no IoARRData nem permissões por linha nos eventos GPS e Sensor.

## Perfil reforçado do Compose

Use este perfil para testes locais ou de pré-produção. Implemente o sistema completo de produção a partir de `deploy/kubernetes/` na [raiz do IoARR](../../docs/deployment.md). Para testar o Kafka, injete as variáveis de `.env.example` a partir do gestor de segredos no processo do Compose antes do arranque.

```powershell
docker compose -f docker-compose.yml -f docker-compose.prod.yml --profile ioarriot up --build
```

### Variáveis obrigatórias

- `CORE_DJANGO_SECRET_KEY`, `GPS_DJANGO_SECRET_KEY`, `SENSOR_DJANGO_SECRET_KEY`
- `CORE_DJANGO_ALLOWED_HOSTS`, `GPS_DJANGO_ALLOWED_HOSTS`, `SENSOR_DJANGO_ALLOWED_HOSTS`
- `CORE_DATABASE_HOST`, `GPS_DATABASE_HOST`, `SENSOR_DATABASE_HOST`
- `CORE_DATABASE_USER`, `GPS_DATABASE_USER`, `SENSOR_DATABASE_USER`
- `CORE_DATABASE_PASSWORD`, `GPS_DATABASE_PASSWORD`, `SENSOR_DATABASE_PASSWORD`
- `DATABASE_SSLMODE=verify-full`, `DATABASE_SSLROOTCERT_SOURCE` (caminho da CA do PostgreSQL)
- `IOARRDATA_INGEST_TOKEN` (GPS, Sensor)
- `IOARRDATA_KAFKA_BOOTSTRAP_SERVERS`, `IOARRDATA_KAFKA_SASL_USERNAME`, `IOARRDATA_KAFKA_SASL_PASSWORD`, `IOARRDATA_KAFKA_SSL_CAFILE_SOURCE`

Os contentores executam `python manage.py check --deploy` antes das migrações. Exigem HTTPS, HSTS, verificação do certificado e nome do servidor PostgreSQL e um token de ingestão para GPS e Sensor. O `docker-compose.prod.yml` monta os dois certificados de CA apenas para leitura em `/run/secrets` e exige `SASL_SSL`, verificação do nome do servidor Kafka e credenciais SASL preenchidas. Nunca guarde palavras-passe de produção em `.env` ou no Git.

### Variáveis opcionais e valores predefinidos

- `CORE_DATABASE_NAME`, `GPS_DATABASE_NAME`, `SENSOR_DATABASE_NAME`
- `IOARRDATA_KAFKA_AUTO_OFFSET_RESET`, `IOARRDATA_KAFKA_MAX_RECORDS`, `IOARRDATA_KAFKA_POLL_TIMEOUT_MS`
- `IOARRDATA_KAFKA_SASL_MECHANISM` → `SCRAM-SHA-512`
- `IOARRDATA_KAFKA_SSL_CERTFILE`, `IOARRDATA_KAFKA_SSL_KEYFILE` (identidade TLS de cliente opcional fora do perfil padrão)
- `IOARRDATA_GPS_KAFKA_TOPIC`, `IOARRDATA_GPS_KAFKA_GROUP_ID`, `IOARRDATA_SENSOR_KAFKA_TOPIC`, `IOARRDATA_SENSOR_KAFKA_GROUP_ID`
- `SENTRY_DSN`, `SENTRY_ENVIRONMENT`, `SENTRY_TRACES_SAMPLE_RATE`, `SENTRY_SEND_DEFAULT_PII`
- `DJANGO_SECURE_SSL_REDIRECT`, `DJANGO_SECURE_HSTS_INCLUDE_SUBDOMAINS`, `DJANGO_SECURE_HSTS_PRELOAD` → `true`
- `DJANGO_SECURE_HSTS_SECONDS` → `31536000`

Em produção é obrigatório `DJANGO_DEBUG=false`. O arranque rejeita valores inválidos.

- `DATABASE_CONN_MAX_AGE`, `DJANGO_SECURE_HSTS_SECONDS` — números inteiros não negativos.
- `SENTRY_TRACES_SAMPLE_RATE` — `0` ≤ taxa ≤ `1`.

## Operação

- `/metrics/` — métricas compatíveis com o Prometheus.
- Aplique as migrações de cada camada antes de aceitar tráfego.
- Utilize o modelo vazio `.env.example` localmente. Injete os segredos de produção sem ficheiros persistentes.
- `docker-compose.dev.yml`, `docker-compose.staging.yml` — vazios, sem alterações de configuração.
