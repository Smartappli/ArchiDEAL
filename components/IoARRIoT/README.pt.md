# IoARRIoT

[English](README.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Nederlands](README.nl.md) · [Español](README.es.md) · **Português**

[![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![GitHub Pages](https://img.shields.io/badge/docs-IoARR-006451)](https://smartappli.github.io/IoARR/)

[IoARR](../../README.pt.md) · [Manual](https://smartappli.github.io/IoARR/pt/) · [Exercícios interativos](https://smartappli.github.io/IoARR/lab.html#pt/34-lag)

Uma estação envia a temperatura, um localizador GPS comunica a posição e uma câmara anuncia uma nova gravação. O IoARRIoT verifica se cada mensagem respeita o respetivo esquema e processa o fluxo de dados. Também agenda tarefas e guarda os registos que permitem identificar a origem de cada conjunto de dados. Os exemplos abrangem a investigação em produção animal, a agricultura de precisão e a IoT industrial.

## Porquê escolher o IoARRIoT

Antes de aumentar a escala, confirme que uma fonte de campo e um contrato de eventos produzem um resultado reprodutível para uma decisão operacional. Os projetos-piloto podem abranger telemetria animal, descodificação WildFi, agricultura de precisão, segurança industrial, publicação de dados científicos, partilha de dados na UE, alojamento gerido e integração de dispositivos ou plataformas.

## Primeiros passos

1. [Catálogo de casos de utilização](docs/community/use-case-catalog.md) — avaliar a adequação.
2. [Comparação de arquiteturas](docs/community/architecture-comparison-guide.md) — comparar alternativas.
3. [Avaliação rápida](docs/community/quick-evaluation-path.md) — capturar o primeiro evento no Kafka.
4. [Material para o responsável interno](docs/community/internal-champion-kit.md) — apresentar a proposta à equipa.
5. [Guia do projeto-piloto](docs/community/demo-pilot-playbook.md) — planear um ensaio de 30 dias.
6. [Grelha de validação do projeto-piloto](docs/community/validation-scorecard.md) — avaliar os resultados.
7. [Material de lançamento público](docs/community/public-launch-kit.md) — publicar resultados, experiências ou notas de integração aprovados.

## Âmbito da plataforma

| Área | Função | Componentes principais |
| --- | --- | --- |
| Ingestão | Receção segura por MQTT e encaminhamento para o Kafka | VerneMQ, MQTT → Kafka (Rust) |
| Eventos | Transporte persistente e gestão de esquemas | Kafka KRaft, Apicurio Registry |
| Armazenamento de objetos | Ficheiros multimédia originais e derivados | RustFS S3 local, S3 gerido em produção |
| Processamento | Fluxos, extração de características, repetição e carregamento histórico | Flink Kubernetes Operator, Beam, Airflow |
| SQL | Estado operacional e reutilização de ligações | TimescaleDB, Patroni, HAProxy, PgBouncer |
| Operação | Monitorização, controlo e provas de conformidade | Prometheus, Grafana, Management Console |

## Sítio e adoção

- [Sítio público](https://smartappli.io/)
- [Repositório do sítio](https://github.com/Smartappli/DEALWebsite)
- [Guia de adoção](docs/community/adoption-playbook.md)
- [Divulgação da arquitetura](docs/community/architecture-popularity-playbook.md)
- [Plano para obter estrelas no GitHub](docs/community/github-star-growth-plan.md)
- [Catálogo de casos de utilização](docs/community/use-case-catalog.md)
- [Avaliação rápida](docs/community/quick-evaluation-path.md)
- [Comparação de arquiteturas](docs/community/architecture-comparison-guide.md)
- [Material para o responsável interno](docs/community/internal-champion-kit.md)
- [Material de lançamento público](docs/community/public-launch-kit.md)
- [Primeira discussão no GitHub](docs/community/first-github-discussion.md)
- [Etapas de adoção](docs/community/adoption-funnel.md)
- [Criação da comunidade de utilizadores](docs/community/user-community-launch-plan.md)
- [Guia de iniciação](docs/community/user-onboarding-guide.md)
- [Encontros da comunidade](docs/community/community-rituals.md)
- [Acompanhamento dos comentários](docs/community/user-feedback-loop.md)
- [Guia da comunidade de desenvolvimento](docs/community/developer-community-playbook.md)
- [Primeiros contributos](docs/community/contributor-onboarding.md)
- [Governação da comunidade](docs/community/community-governance.md)
- [Temas para iniciar discussões](docs/community/seed-discussions.md)
- [Guia do projeto-piloto](docs/community/demo-pilot-playbook.md)
- [Guia para parceiros de integração](docs/community/integration-partner-guide.md)
- [Grelha de validação do projeto-piloto](docs/community/validation-scorecard.md)
- [Modelo de relato de experiência](docs/community/adopter-story-template.md)
- [Discussões da comunidade](https://github.com/Smartappli/IoARR/discussions)
- [Roteiro](ROADMAP.md)
- [Política de suporte](SUPPORT.md)
- [Referências públicas](ADOPTERS.md)

Execute o teste local antes do projeto-piloto de 30 dias. Escolha uma fonte e um resultado e aplique depois as proteções de produção. Use o GitHub Discussions para perguntas, os pedidos de correção para erros confirmados ou alterações concretas e o modelo para os resultados do piloto. Transforme as perguntas frequentes em documentação ou testes.

## Arquitetura

```mermaid
flowchart LR
  Device["Dispositivos IoT"] --> MQTT["Broker MQTT"]
  Media["Produtores multimédia"] --> S3["Armazenamento compatível com S3"]
  MQTT --> Bridge["Ponte MQTT-Kafka"]
  Bridge --> Kafka[(Kafka)]
  S3 --> Kafka
  Registry[Apicurio Registry] -. "Gestão de esquemas" .-> Kafka
  Kafka --> Flink["Tarefa gerida pelo Flink Operator"]
  Flink --> Derived[(features.events / state.latest)]
  Kafka --> Beam["Fluxos do Beam"]
  Airflow["Orquestração com Airflow"] --> S3
  Airflow --> Kafka
  Kafka --> State[("TimescaleDB e armazenamento a jusante")]
  Prometheus[Prometheus] --> Grafana[Grafana]
  Console["Consola de gestão"] --> Airflow
  Console --> Registry
  Console --> Flink
```

### Princípios da arquitetura de produção

- O Kubernetes é o destino principal de produção. O Docker Swarm suporta implementações simples e testes básicos.
- Externalize os serviços com estado, salvo quando geridos por um operador dedicado.
- Kafka `SASL_SSL`, MQTT TLS, S3 TLS, ligações privadas ao PostgreSQL e ao Redis.
- Kubernetes — políticas de rede que bloqueiam por predefinição, Pod Security `restricted`, etiquetas imutáveis, sondas de disponibilidade e atividade, HPA, PDB, distribuição por topologia.
- Injete os segredos através de um gestor, do External Secrets Operator ou de um mecanismo externo equivalente.
- O Flink gere o estado em produção. O normalizador sem estado em Rust requer seleção explícita.
- As imagens de produção são assinadas sem chaves persistentes. Uma política de admissão opcional verifica a identidade do fluxo protegido.

## Estrutura do repositório

| Diretório | Conteúdo |
| --- | --- |
| [`.github/workflows/`](.github/workflows/) | CI, análises, compilação e validação da implementação |
| [`airflow/dags/`](airflow/dags/) | DAG do Airflow |
| [`apicurio/bootstrap/`](apicurio/bootstrap/) | Esquemas iniciais do registo |
| [`ioarriot_contracts/`](ioarriot_contracts/) | Funções Python para testes e fluxos de eventos |
| [`deploy/kubernetes/base/`](deploy/kubernetes/base/) | Manifestos base do Kubernetes |
| [`deploy/kubernetes/processing/`](deploy/kubernetes/processing/) | Flink ou Rust, alternativas exclusivas |
| [`deploy/kubernetes/overlays/production/`](deploy/kubernetes/overlays/production/) | Personalização de produção com Kustomize |
| [`deploy/swarm/`](deploy/swarm/) | Ambiente Swarm e testes básicos |
| [`docs/`](docs/) | Arquitetura, conformidade e procedimentos |
| [`flink/jobs/`](flink/jobs/) | Processamento de fluxos com PyFlink |
| [`management-console/`](management-console/) | Consola interna |
| [`mqtt-kafka-bridge/`](mqtt-kafka-bridge/) | Ponte de MQTT para Kafka em Rust |
| [`stream-normalizer/`](stream-normalizer/) | Normalizador leve em Rust entre tópicos Kafka |
| [`ioarriot-event-contracts/`](ioarriot-event-contracts/) | Contratos e validadores partilhados em Rust |
| [`wildfi-decoder-runner/`](wildfi-decoder-runner/) | Lançador em Rust do descodificador Java do WildFi |
| [`pipelines/`](pipelines/) | Repetição e carregamento histórico |
| [`scripts/`](scripts/) | Preparação e testes básicos |
| [`tests/`](tests/) | Testes unitários, de integração e de implementação |
| [`wildfi-decoder/`](wildfi-decoder/) | Imagem de descodificação binária offline |

## Tópicos de eventos

| Tópico | Função |
| --- | --- |
| `raw.sensor` | Telemetria e medições WildFi descodificadas |
| `raw.gps` | GPS / GNSS |
| `raw.image2d.meta`, `raw.image3d.meta` | Metadados de imagens 2D e 3D |
| `raw.video2d.meta`, `raw.video3d.meta` | Metadados de vídeos 2D e 3D |
| `media.object.events` | Avisos do armazenamento de objetos |
| `features.events` | Características derivadas |
| `state.latest` | Último estado após compactação |
| `dlq.events` | Eventos inválidos ou sem rota |

Tópicos de governação, segurança, resiliência e conformidade (Data Act, DGA) — [`docker-compose.yml`](docker-compose.yml), [`apicurio/bootstrap/`](apicurio/bootstrap/), [procedimento](docs/runbooks/security-resilience-compliance.md).

Tópicos e identidades de produção independentes do fornecedor — [`deploy/kafka/topics.yaml`](deploy/kafka/topics.yaml).

## Desenvolvimento local

### Requisitos

- Docker Engine + Compose v2
- Python 3.12+ (`uv`) — testes locais e ferramentas reprodutíveis
- Rust — testes nativos da ponte MQTT-Kafka
- `kubectl` — gerar os manifestos do Kubernetes

### Configurar segredos locais

Trabalhe em `components/IoARRIoT`. Copie o modelo apenas se `.env` não existir.

```bash
test -f .env || cp .env.example .env
mkdir -p secrets
```

Preencha os ficheiros indicados nos procedimentos e em `.env.example`. Nunca guarde segredos no Git. As exclusões estão definidas em `.gitignore`, `.dockerignore` (`.env`, `secrets/`).

### Iniciar o ambiente de desenvolvimento

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml up -d --build
```

Para processar dados entre tópicos do Kafka sem estado, escolha o perfil do normalizador Rust como alternativa à tarefa mínima do PyFlink. Execute ambos sobre `features.events` e `state.latest` apenas para os comparar deliberadamente.

```bash
docker compose --profile rust-normalizer -f docker-compose.yml up -d --build stream-normalizer
```

| Serviço | Endereço de desenvolvimento |
|---|---|
| Airflow | `http://localhost:8088` |
| Flink | `http://localhost:8081` |
| Apicurio Registry | `http://localhost:8082/apis/registry/v3` |
| Management Console | `http://localhost:8090` |
| Grafana | `http://localhost:3000` |
| Prometheus | `http://localhost:9090` |
| RustFS S3 | `http://127.0.0.1:9000` |
| RustFS Console | `http://127.0.0.1:9001` |

### Armazenamento local de objetos

No `.env`, gere valores distintos para `RUSTFS_ACCESS_KEY` e `RUSTFS_SECRET_KEY` executando `openssl rand -hex 16` duas vezes. O Compose monta as chaves como segredos para o RustFS, a inicialização dos buckets e o Flink. O Airflow e o Beam leem as mesmas credenciais nas variáveis de ambiente do SDK da AWS.

Quatro nós RustFS têm volumes Docker separados no mesmo servidor. O HAProxy encaminha os pedidos S3 por caminho para os nós operacionais. Em desenvolvimento, a API e a primeira consola usam a interface de loopback. O Kubernetes e o Swarm utilizam S3 externo.

- S3 — `http://rustfs:9000` (`us-east-1`)
- Caddy — `https://storage.<STORAGE_BASE_DOMAIN>` (ECDSA P-384 para novos certificados)
- Prometheus → HAProxy — `rustfs:8405/metrics`
- **RustFS S3 Storage** — disponibilidade dos nós e tráfego S3

`rustfs-init` cria seis buckets multimédia com controlo de versões, além de `flink-checkpoints`, `flink-savepoints`.

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml up -d --wait rustfs
docker compose -f docker-compose.yml -f docker-compose.dev.yml run --rm --no-deps rustfs-init
```

`bash scripts/smoke-rustfs.sh` verifica a inicialização e obtém duas versões de um objeto num projeto Compose isolado que remove no fim.

### Cluster local de bases de dados

Os três nós Patroni utilizam PostgreSQL 19.0 + PostGIS 3.7. TimescaleDB 2.33.0-dev — [commit fixado de main](https://github.com/timescale/timescaledb/commit/dc8715d7935b10f9dd552bc48757a0d93b2113e6).

Esta versão de desenvolvimento aguarda o suporte oficial do PostgreSQL 19. O Dockerfile verifica o arquivo de código-fonte com SHA-256. Atualize o commit e a soma de verificação em conjunto.

O Debezium publica `public` e `_timescaledb_internal`. Captura as tabelas da aplicação em `public` e transmite as escritas posteriores dos fragmentos para `appdb.public.<hypertable>`. O Debezium 3.6.4 consulta colunas removidas no TimescaleDB 2.29. A imagem local do Connect recompila o leitor para `timescaledb_information.chunks`.

```bash
docker compose up -d --build --wait haproxy
docker compose exec -T pg1 patronictl -c /home/postgres/postgres.yml list
docker compose exec -T pg1 psql -U postgres -d appdb -c 'SELECT version()' -c '\dx'
```

### Flink

Após alterar dependências, execute `docker compose build flink-jobmanager`. A imagem inclui o PyFlink 2.2.2, o conector do Kafka, um serializador JVM para chaves de entidade e valores JSON de `state.latest` e o exportador do Prometheus. Ative apenas o sistema de ficheiros S3 em `ENABLE_BUILT_IN_PLUGINS`.

### Teste de ponta a ponta

```bash
bash scripts/smoke-e2e.sh
```

O teste inicia os serviços principais, submete a tarefa mínima do Flink, publica exemplos MQTT, verifica os tópicos Kafka e os artefactos do Apicurio e recolhe diagnósticos em caso de falha.

## Implementação em produção

### Kubernetes

[`deploy/kubernetes/overlays/production`](deploy/kubernetes/overlays/production/)

1. Substitua cada etiqueta `sha-REPLACE_WITH_RELEASE_SHA` por uma etiqueta SHA imutável da versão.
2. Substitua os endereços de exemplo em `runtime-config.production.example.env`.
3. Forneça `ioarriot-secrets` através de um gestor de segredos ou do External Secrets Operator.
4. Restrinja `ipBlock` da NetworkPolicy aos CIDR privados das dependências reais.
5. Confirme a instalação do metrics-server ou de outro fornecedor de métricas para o HPA.

```bash
kubectl kustomize deploy/kubernetes/overlays/production >/tmp/ioarriot-production.yaml
```

Após gerar os manifestos localmente, aplique-os por GitOps ou pelo processo de implementação depois de substituir todos os valores de exemplo.

### Docker Swarm

[`deploy/swarm/ioarriot-stack.yml`](deploy/swarm/ioarriot-stack.yml) requer serviços externos (Kafka, MQTT, S3, PostgreSQL, Redis). Crie primeiro os [segredos do Swarm](deploy/swarm/README.md).

```bash
docker stack config -c deploy/swarm/ioarriot-stack.yml
docker stack deploy -c deploy/swarm/ioarriot-stack.yml ioarriot
```

## Segurança em execução

- Kafka `SASL_SSL` + SCRAM, MQTT TLS (porta predefinida `8883`).
- Exija um token Bearer na consola para `/api/*` e cada escrita.
- Aplique Pod Security `restricted` nos espaços de produção e testes de CI. Bloqueie o tráfego por predefinição.
- Rejeite etiquetas mutáveis e marcadores em CI. Defina recursos e sondas, remova as capacidades Linux e desative a montagem automática de tokens de contas de serviço.

### Entrega e duplicados

A entrega ocorre pelo menos uma vez. A ponte Rust confirma MQTT QoS 1 após confirmação do Kafka. O normalizador regista as posições de origem após a confirmação dos dois registos derivados. Os produtores idempotentes evitam duplicados por novas tentativas internas. Os consumidores devem tratar duplicados se o processo parar entre a entrega e a confirmação à origem.

Inclua um identificador de origem estável (`event_id`, `message_id`, `measurement_id`, `sequence`, `counter`).

A ponte gera um hash de 64 caracteres que se mantém em cada reenvio. Sem identificação, cada entrega recebe um novo identificador. Podem ocorrer duplicados, mas preservam-se medições reais repetidas com o mesmo conteúdo.

### `/metrics`

A ponte indica disponibilidade, entregas MQTT, transferências persistentes, registos DLQ, erros do ciclo e latência de confirmação do Kafka. A disponibilidade exige SUBACK com QoS 1 para cada subscrição e uma consulta bem-sucedida dos metadados do Kafka. A recusa por ACL ou redução de QoS causa uma falha no ciclo.

- Kafka — verificação a cada 15 s com limite de 5 s mesmo sem tráfego.
- Entrada na fila ≤ 5 s · entrega ao broker ≤ 30 s.
- `received_total` conta reenvios e volta a zero ao reiniciar. A razão entre contadores não mede eventos únicos em 30 dias.
- IoARR Kubernetes — `PodMonitor` · [Limites da medição](../../docs/slo.md).

## Testes e controlos de qualidade

```bash
uv run python -m unittest discover -s tests/unit -p "test_*.py" -v
cargo fmt --check --all
cargo clippy --workspace --locked -- -D warnings
cargo test --workspace --locked
uv run python -m unittest -v tests/integration/test_platform_integration.py
uv run --with PyYAML python -m unittest -v tests/deployment/test_deployment_readiness.py
uv run python -m unittest -v tests/test_application_smoke.py
```

Os fluxos do componente incluem ainda estas verificações.

- Pre-commit — YAML, JSON, Ruff, Mypy, djLint.
- CodeQL, Bandit, OSSAR, OSV Scanner, SonarQube, envio de cobertura para o Codacy.
- Compilação de imagens com SBOM e comprovativos de proveniência.
- Geração de manifestos e simulação no servidor Kubernetes, geração e testes básicos no Swarm, implementação da ponte no kind.

## Operação e procedimentos

- [Operação](docs/runbooks/operations.md)
- [Cópia de segurança e restauro](docs/runbooks/backup-restore.md)
- [Reforço da segurança](docs/runbooks/security-hardening.md)
- [Segurança, resiliência e conformidade](docs/runbooks/security-resilience-compliance.md)
- [Ingestão WildFi](docs/runbooks/wildfi-ingestion.md)
- [Regulamento Governação de Dados](docs/runbooks/data-governance-act.md)
- [Regulamento dos Dados](docs/runbooks/data-act.md)
- [Catálogo de dados e plano de gestão](docs/runbooks/data-management-plan.md)
- [Exportação para o Zenodo](docs/runbooks/zenodo-export.md)
- [Exportação para o OpenAIRE](docs/runbooks/openaire-export.md)

A [wiki com controlo de versões](docs/wiki/) documenta a arquitetura de produção, a implementação, a configuração, os procedimentos, o dimensionamento e as verificações de segurança.

## Suporte para WildFi

- MQTT — `$share/ingestors/wildfi/#`
- GPS / GNSS → `raw.gps`
- IMU, ambiente, proximidade, movimento, metadados → `raw.sensor`
- `wildfi-decoder` — descodificação binária offline com um lançador Rust e uma versão fixa do descodificador Java.

[WildFi](docs/runbooks/wildfi-ingestion.md) · [`wildfi-decoder-config.yaml`](deploy/kubernetes/overlays/production/wildfi-decoder-config.yaml) · [`wildfi-decoder-job.yaml`](deploy/kubernetes/overlays/production/wildfi-decoder-job.yaml)

## Como contribuir

Antes de abrir um pedido de integração, consulte [CONTRIBUTING.md](CONTRIBUTING.md).

[Primeiros contributos](docs/community/contributor-onboarding.md) · [Guia da comunidade de desenvolvimento](docs/community/developer-community-playbook.md) · [Governação da comunidade](docs/community/community-governance.md)

1. Inclua testes e execute as verificações acima.
2. Se a implementação mudar, gere os manifestos do Kubernetes e do Swarm sem marcadores em produção.
3. Atualize o README, a wiki, os procedimentos e os guias quando houver alterações visíveis. Crie um commit específico e envie-o para o GitHub.

[Código de conduta](CODE_OF_CONDUCT.md) · [Comunicar problemas de segurança em privado](SECURITY.md)

## Licença

[LICENSE](LICENSE)
