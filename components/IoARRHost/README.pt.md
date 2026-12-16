# IoARRHost

[English](README.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Nederlands](README.nl.md) · [Español](README.es.md) · **Português**

[![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![GitHub Pages](https://img.shields.io/badge/docs-IoARR-006451)](https://smartappli.github.io/IoARR/)

[IoARR](../../README.pt.md) · [Manual](https://smartappli.github.io/IoARR/pt/) · [Exercícios interativos](https://smartappli.github.io/IoARR/lab.html#pt/35-release)

Que versão publicou e qual está em execução? O IoARRHost mantém o catálogo de aplicações do [Smartappli/IoARR](../../README.pt.md) e conserva os metadados de cada versão publicada. Verifica o estado dos serviços e gere as rotas do Apache APISIX. O Granian executa a aplicação Django 6 através de ASGI.

Publicar uma versão fixa os hashes das imagens e os perfis de execução verificados. Implementar uma versão revista no Kubernetes exige um pedido explícito à API de execução. Um processo e um controlador isolado reconciliam o estado de forma assíncrona. A criação de imagens, os domínios próprios e as quotas por inquilino ficam fora deste serviço.

## Funções e arquitetura

Registe módulos que podem ser ativados (`apps.hosting.Module`), sincronize o estado das aplicações com o GitHub e publique rotas do APISIX a pedido ou através de webhooks assinados do GitHub.

```mermaid
flowchart TD
  GitHub["Smartappli/IoARR"] -->|webhook / API| App["Django 6 ASGI + Granian"]
  App --> Hosting["apps.hosting"]
  App --> Gateway["apps.gateway"]
  App --> Valkey["Valkey"]
  Gateway -->|Admin API| APISIX["Apache APISIX"]
  APISIX --> Services["Serviços de destino"]
  Hosting --> Queue[("Fila de operações")]
  Queue --> Worker["process_runtime_operations"]
  Worker -->|TLS| Controller["runtime-controller"]
  Controller --> Kubernetes
```

| Diretório | Função |
| --- | --- |
| [`ioarrhost/settings/`](ioarrhost/settings/) | Definições (`base`, `dev`, `prod`, `env`) |
| [`apps/hosting/`](apps/hosting/) | Catálogo e API REST de módulos, aplicações, versões e conjuntos de dados |
| [`apps/gateway/`](apps/gateway/) | Integração e orquestração do GitHub e do APISIX |
| [`infra/apisix/`](infra/apisix/) | Exemplo de rota para APISIX autónomo |

## Rotas principais

### Estado e porta de entrada

- `GET /api/gateway/health/live/` — apenas o processo local, sem dependências externas.
- `GET /api/gateway/health/ready/` — PostgreSQL + Valkey. `503` se algum estiver indisponível.
- `GET /api/gateway/health/` — nome alternativo de compatibilidade para a verificação de disponibilidade.
- `POST /api/gateway/github/sync/` — obtém o último commit de um repositório autorizado. O nome deve coincidir com a configuração. O ramo é enviado ao GitHub como parâmetro de consulta.
- `GET /api/gateway/github/repositories/` — repositórios, eventos permitidos, módulos associados e rotas públicas.
- `POST /api/gateway/github/webhook/` — publicação assinada de rotas. Cabeçalhos obrigatórios — `X-Hub-Signature-256`, `X-GitHub-Event`, `X-GitHub-Delivery`. Cada entrega é processada no máximo uma vez em 24 horas.

### Pré-visualização e publicação de rotas APISIX

`POST /api/gateway/apisix/publish/`

1. `dry_run=true` — pré-visualize o conteúdo sem chamar a API de administração do APISIX. O corpo e o cabeçalho `ETag` contêm o mesmo ETag forte determinístico.
2. `dry_run=false` — envie exatamente esse ETag em `If-Match`. O APISIX recebe o conteúdo que passou na comparação.

| HTTP | Motivo |
| --- | --- |
| `428` | Pré-condição em falta |
| `400` | ETag inválido |
| `412` | Conteúdo alterado após a pré-visualização |
| `409` · `code=module_disabled` | Módulo desativado na base. Também bloqueia a pré-visualização e não recorre ao manifesto. |
| `400` · `code=module_unknown` | Identificador ausente da base e dos manifestos |
| `409` · `code=module_not_production_ready` | A produção exige um manifesto revisto com `production_ready=true` |

As rotas de produção herdam os módulos de monitorização. Só o IoARRHost, o IoARRIoT e as três camadas do IoARRData recebem o token OIDC em `Authorization` e o verificam por introspeção. Os restantes destinos removem `Authorization` e `X-Forwarded-Access-Token`. Em desenvolvimento mantém-se o cabeçalho de autorização recebido e o OpenTelemetry só é ativado com um coletor local.

Antes da pré-visualização e publicação, o IoARRHost rejeita caminhos ambíguos ou codificados e sobreposições exatas, ascendentes ou descendentes com rotas iniciais ou outros módulos ativos. Só a inicialização pode criar ou substituir as suas rotas, mesmo com identificador, caminho e destino idênticos. Os seguintes prefixos estão reservados.

`/oauth2` · `/healthz` · `/readyz` · `/apisix` · `/ioarrhost` · `/ioarriot` · `/ioarrdata`

### Catálogo e administração

- `GET/POST /api/hosting/modules/` — gerir módulos alojados.
- `GET/POST /api/hosting/tools/` — ferramentas associáveis a vários módulos.
- `GET/POST /api/hosting/applications/` — aplicações com vários módulos, sem implementação automática.
- `POST /api/hosting/autodiscover/` — detetar módulos, ferramentas e aplicações a partir dos manifestos.
- `GET /hosting/manage/` — gerir módulos, ferramentas, conjuntos visíveis, aplicações e deteção.
- `POST /i18n/setlang/` — alterar o idioma da interface.

### Implementações Kubernetes

- `GET /api/hosting/runtime-environments/` — ambientes autorizados e capacidades.
- `GET/POST /api/hosting/deployments/` — estado pretendido e observado, criação assíncrona. Filtros — `application_id`, `environment`, `observed_state`, `active=true|false`. [IoARRInterface](../IoARRInterface/README.pt.md) percorre todas as páginas ativas para que as entradas eliminadas não ocultem implementações geríveis.
- `GET/PATCH/DELETE /api/hosting/deployments/{uuid}/` — consultar, configurar condicionalmente ou remover com um ETag forte.
- `POST /api/hosting/deployments/{uuid}/actions/` — `start`, `stop`, `restart`, `scale` (conforme as capacidades do ambiente).
- `GET /api/hosting/deployments/{uuid}/operations/` · `GET /api/hosting/operations/{uuid}/` — histórico persistente. As operações ativas aparecem primeiro para retomar o acompanhamento após recarregar.
- `POST /api/hosting/deployments/{uuid}/log-requests/` — uma captura temporária e limitada de registos de um componente de cada vez por implementação. As ações, a configuração e a remoção continuam disponíveis.

### Conjuntos de dados e gestão de identidades

- `GET/POST /api/hosting/datasets/` — catálogo e listas de visibilidade.
- `GET /api/hosting/dataset-principals/` · APISIX `GET /ioarrhost/api/hosting/dataset-principals/` — diretório reservado ao pessoal para editar ACL. Devolve identificadores, etiquetas, endereços de correio úteis, estados, tipos de identidade, grupos e um indicador separado da autorização de aprovisionamento OIDC. Exclui atributos OIDC, listas de permissões e tokens.
- `GET/POST /api/iam/users/` — utilizadores, grupos, permissões e `set-password`.
- `GET/POST /api/iam/oidc-identities/` — listar e criar identidades técnicas OIDC para ACL, apenas superutilizadores.
- `GET/POST /api/iam/groups/` — grupos, perfis e permissões.
- `GET /api/iam/permissions/` — catálogo de permissões do Django.
- `GET /iam/manage/` — consola de gestão IAM.

## SDK de cliente para ferramentas e aplicações

Execute os exemplos em `components/IoARRHost`. `YOUR_TOKEN` é um marcador. Mantenha as credenciais locais fora do Git.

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

## Manifestos de alojamento e encaminhamento

| Origem | Obrigatórios | Opcionais |
| --- | --- | --- |
| `manifests/modules/*.json` | `name`, `slug`, `image` | `branch`, `repository_owner`, `repository_name`, `source_path`, `deployment_target`, `public_path`, `upstream_host`, `upstream_port`, `healthcheck_path`, `contract_topics`, `production_ready`, `enabled` |
| `manifests/tools/*.json`, `manifests/applications/*.json` | `name`, `slug` | `description`, `enabled`, `module_slugs`, `version` (SemVer), `version_notes` |

Manifestos de repositórios ([`manifests/repositories/*.json`](manifests/repositories/))

- `repository_full_name`, `allowed_events`
- `source_dependency` (`type`, `repository_full_name`, `versioning`, `version`, `ref`, `commit_sha`)
- `path_mappings` (`prefix`, `module_slug`)
- `route_defaults` (`module_slug`, `public_path`, `upstream_host`, `upstream_port`)

A deteção cria ou atualiza `Module`, `Tool` e `HostedApplication`, sincroniza ligações e regista uma versão imutável se existir `version`. A revisão só avança quando mudam os metadados, as ligações ou a versão atual. Repetir o conteúdo não tem efeito. Reutilizar o número com notas diferentes anula a deteção.

Os manifestos dos repositórios associam webhooks do GitHub aos módulos e definem rotas predefinidas do APISIX sem criar registos na base. Cada `source_path` do `Smartappli/IoARR` exige uma entrada correspondente em `path_mappings`.

### Idiomas da interface de gestão

`/hosting/manage/` — O seletor disponibiliza árabe, chinês simplificado, inglês, francês, russo e espanhol.

[`locale/<lang>/LC_MESSAGES/django.po`](locale/)

## Versões de ferramentas e aplicações

`Tool` / `HostedApplication` — versão atual (`current_version`), data de publicação (`released_at`), histórico (`versions`). Filtro — `?current_version=<semver>`.

- `GET /api/hosting/tools/{id}/versions/`
- `POST /api/hosting/tools/{id}/versions/` — `{ "version": "1.2.3", "notes": "...", "source": "manual" }`
- `GET /api/hosting/applications/{id}/versions/`
- `POST /api/hosting/applications/{id}/versions/` — `If-Match` (ETag forte atual da aplicação).

| HTTP | Resultado da publicação |
| --- | --- |
| `201` | Nova versão. Só a publicação atualiza os dois campos de leitura do catálogo. |
| `200` | Mesmo número, `notes` e `source`. Devolve a versão existente sem alterar datas, revisão ou referência do catálogo nem emitir eventos. |
| `409` · `code=version_conflict` | Metadados diferentes para o mesmo número. Sem alterações. |

O histórico, a captura protegida por hash, a referência do catálogo e o incremento de `HostedApplication.revision` formam uma operação atómica. O mesmo bloqueio de linha protege `If-Match`. As respostas de sucesso incluem o ETag atual, mesmo ao repetir o pedido com a revisão atual. Todas as imagens e perfis têm de ser elegíveis para a implementação.

## Execução no Kubernetes

A API de execução devolve `503` até definir `IOARRHOST_RUNTIME_ENABLED=true`. O servidor web valida os perfis e guarda as operações de forma persistente sem credenciais do Kubernetes. Um processo separado reserva uma operação em fila e chama o controlador interno por TLS com um token Bearer. Escolha a execução contínua ou única.

```bash
python manage.py process_runtime_operations
python manage.py process_runtime_operations --once
```

| Rota do processo | Verificação |
| --- | --- |
| `/health/ready` | Ciclo recente e acesso à base da fila |
| `/health/live` | Falha após dois intervalos de sinal de vida para que o Kubernetes reinicie um processo bloqueado |
| `/metrics` | Dimensão e idade da fila por estado, tipos de operação, reservas expiradas e falhas ativas do controlador |

O processo utiliza uma interface dedicada. As etiquetas excluem identificadores de aplicação, implementação e idempotência. O controlador também disponibiliza `/metrics` por TLS para verificar o acesso ao Kubernetes. A NetworkPolicy permite apenas o acesso do Prometheus.

### Ciclo de vida de uma operação

Cada alteração exige uma `Idempotency-Key` de 8 a 128 caracteres permitidos. Use o ETag de `HostedApplication` para criar e o da implementação para configurar, executar ações, solicitar registos e eliminar. `202` indica que a operação está na fila. Consulte a operação para conhecer o resultado final.

Cada módulo registado na publicação deve cumprir estas condições.

1. Módulo ativo, destino Kubernetes e identificador compatível com o ambiente.
2. Imagem imutável permitida pela política do ambiente (`repository@sha256:<64 hex>`).
3. Perfil ativo e verificado cujo hash corresponde exatamente à porta, sonda, recursos, chaves de configuração e regras de rede.

O ambiente limita as capturas de registos. A cache elimina-as após cinco minutos. A resposta inclui `Cache-Control: private, no-store`. Os domínios próprios exigem uma transação comum para DNS, certificados e retornos OIDC. O controlador rejeita domínios e FQDN em `network_egress` enquanto a rede não conseguir aplicar essas regras.

O controlador elimina o ConfigMap de estado após a remoção dos Deployments, Services, HPA e ConfigMaps dos componentes. Repetir `DELETE` sem estado apenas recria dados temporários de limpeza. A admissão de novas implementações recupera registos antigos com `phase=deleted` para preservar a quota do espaço de nomes.

### Configuração do controlador e do processo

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

Em produção, apenas a opção de ativação é partilhada com o servidor web. O processo monta o token do controlador e o conjunto de certificados das CA. Só o pod do controlador tem permissões do Kubernetes no espaço isolado da aplicação.

Um `Lease` do Kubernetes serializa `deploy`, `action` e `undeploy` por implementação. O controlador renova o bloqueio durante as alterações, só assume um bloqueio abandonado após a expiração e liberta-o com pré-condições do Kubernetes. A leitura do estado e dos registos dispensa bloqueio.

- `RUNTIME_CONTROLLER_LEASE_DURATION_SECONDS` — 30 s
- `RUNTIME_CONTROLLER_LEASE_ACQUIRE_TIMEOUT_SECONDS` — 10 s → `429 runtime_busy` (o processo tenta novamente)

### Referências a segredos

Os valores sensíveis são proibidos em `configuration`. Só se aceitam nomes canónicos de `RuntimeEnvironment.policy.allowed_secret_refs` em `secret_refs`. O controlador resolve cada nome como `<RUNTIME_CONTROLLER_SECRET_NAME_PREFIX>-<name>`. Nunca inclua `ioarrapp-` numa referência.

O controlador não pode ler Secrets. Só tem acesso `get` ao ConfigMap do operador `ioarrhost-runtime-secret-catalog` noutro espaço de nomes. Antes de uma alteração, cada entrada JSON deve indicar o nome resolvido e as chaves de ambiente permitidas, sem valores secretos. Um catálogo vazio ou uma entrada em falta ou incoerente bloqueia a alteração. O Kubernetes indica os Secrets ou chaves em falta durante a implementação sem revelar valores.

Crie os Secrets reais, substitua o catálogo imutável e sincronize os mesmos nomes lógicos com o ambiente.

```bash
python manage.py provision_runtime_environment \
  --allowed-secret-ref database \
  --allowed-secret-ref shared-api
```

- Sem opções — criar uma lista vazia no início ou manter a existente.
- `--allowed-secret-ref` — substituir a lista completa.
- `--clear-allowed-secret-refs` — esvaziar explicitamente a lista.

## Gestão de ferramentas e aplicações

### Filtros de módulos

- `?enabled=true|false`
- `?repository=Smartappli/IoARR` · `?repository=IoARR`
- `?repository_owner=Smartappli` · `?repository_name=IoARR`
- `?deployment_target=compose|kubernetes|swarm|external`
- `?has_public_route=true|false`

### Filtros de ferramentas e aplicações

- `?enabled=true|false`
- `?module_slug=<slug>`
- `?search=<text>` — nome, slug, descrição, slug do módulo

### Ligações a módulos

- `POST /api/hosting/tools/{id}/attach-module/` → `{ "module_id": <id> }`
- `POST /api/hosting/tools/{id}/detach-module/` → `{ "module_id": <id> }`
- `GET /api/hosting/tools/{id}/modules/`
- `POST /api/hosting/applications/{id}/attach-module/` → `{ "module_id": <id> }`
- `POST /api/hosting/applications/{id}/detach-module/` → `{ "module_id": <id> }`
- `GET /api/hosting/applications/{id}/modules/`

Cada `HostedApplication` tem uma `revision` positiva apenas de leitura e um ETag forte como `"3"` na resposta de detalhe. Envie esse valor exato em `If-Match` nas alterações, publicações e ligações. Uma alteração efetiva incrementa a revisão e tenta notificar o Core NATS se estiver ativo. Repetir uma associação ou dissociação já efetuada não tem efeito.

`PATCH` · `PUT` · `DELETE` · `attach-module` · `detach-module` · publicação

- `428` — cabeçalho em falta
- `400` — ETag fraco ou malformado
- `412` — revisão desatualizada, resposta com o ETag atual

## Arranque local

Em `components/IoARRHost`, copie o modelo se necessário, substitua os valores de exemplo e inicie o Compose.

```bash
test -f .env || cp .env.example .env
```

```bash
docker compose up
```

- Granian ASGI — [http://localhost:8000](http://localhost:8000). No arranque executam-se `migrate` + `collectstatic`.
- SQLite — `IOARRHOST_DB_PATH` (`/data/db.sqlite3`).
- `valkey` — verificação de estado e volume persistente.
- O APISIX aguarda que a API do Django esteja operacional antes de expor as rotas.

## Segurança e produção

- Substitua todos os marcadores, incluindo `replace-me`. Exponha apenas o APISIX no exterior.
- `DJANGO_ALLOWED_HOSTS` — um valor vazio ou `*` impede o arranque.
- `IOARRHOST_API_TOKENS` — leitura por contas de serviço. `IOARRHOST_ADMIN_API_TOKENS` — administração.
- OIDC — `IOARRHOST_OIDC_INTROSPECTION_URL`, `IOARRHOST_OIDC_ISSUER`, `IOARRHOST_OIDC_AUDIENCE`, `IOARRHOST_OIDC_READ_GROUPS`, `IOARRHOST_OIDC_ADMIN_GROUPS` e credenciais confidenciais do cliente.

A introspeção verifica a atividade do token, o emissor, o público e a pertença ao grupo antes da autenticação. Só o atributo de primeiro nível indicado por `IOARRHOST_OIDC_GROUPS_CLAIM` (por predefinição `groups`) concede acesso de grupo. Os atributos seguintes não concedem privilégios. As ACL diretas persistentes exigem aprovisionamento separado.

`scope` · `scp` · `roles` · `realm_access.roles`

### APISIX

- `APISIX_ROUTE_ALLOWED_UPSTREAM_HOSTS` e/ou `APISIX_ROUTE_ALLOWED_UPSTREAM_SUFFIXES`
- `APISIX_ROUTE_ALLOWED_UPSTREAM_PORTS`
- `APISIX_ROUTE_ALLOWED_UPSTREAMS` — pares exatos `host:port`

Exija um nome DNS dentro do domínio autorizado, uma porta permitida e um par explícito para evitar combinações cruzadas. São recusados endereços IP, `localhost` e metacarateres. Sem política explícita, a publicação dinâmica fica bloqueada em produção. Em desenvolvimento usam-se os manifestos e `APISIX_UPSTREAM_HOST`. `APISIX_ROUTE_RESERVED_PATH_PREFIXES` acrescenta prefixos aos já reservados.

**`409` · `code=route_revocation_unavailable`**

O IoARRHost considera cada `Module` com os três campos de encaminhamento preenchidos como potencialmente publicado. Bloqueia a desativação, eliminação e alterações de nome, caminho ou destino. Os restantes metadados continuam editáveis. Podem eliminar-se módulos sem rota pública. A remoção externa não desbloqueia a operação. A retirada exige um `DELETE` autorizado do APISIX com pré-condição e auditoria persistente. A intervenção direta na API de administração contorna essas garantias e exige um procedimento separado.

### Webhooks, base de dados e dependências

- GitHub — `GITHUB_WEBHOOK_SECRET`, `GITHUB_ALLOWED_REPOSITORIES=Smartappli/IoARR`, `X-GitHub-Delivery` (deduplicação durante 24 horas).
- A produção exige PostgreSQL e recusa SQLite — `IOARRHOST_DATABASE_SSLMODE=verify-full`, `IOARRHOST_DATABASE_SSLROOTCERT`.
- A imagem instala `requirements.lock` com `--require-hashes`. Após atualizar as dependências, gere o ficheiro a partir de `uv.lock`.

```bash
uv export --frozen --no-dev --no-emit-project --format requirements.txt --output-file requirements.lock
```

## ASGI, cache e sessões

- Apenas ASGI, sem ponto de entrada WSGI — `ioarrhost.asgi:application`.
- `granian --interface asgi ioarrhost.asgi:application`
- `SESSION_ENGINE=django.contrib.sessions.backends.cached_db` — persistência em base de dados e cache Valkey.
- `CACHES["default"]` → `VALKEY_URL`. Apenas desenvolvimento isolado — `redis://valkey:6379/1`. A produção exige TLS (`rediss://<host>:6380/1`).
- Ficheiros estáticos — `ServeStatic` + `CompressedManifestStaticFilesStorage`.

## Mensagens internas (NATS)

| Variável | Valor predefinido |
| --- | --- |
| `NATS_URL` | `nats://nats:4222` |
| `NATS_STREAM` | `ioarrhost` |
| `NATS_SUBJECT_PREFIX` | `ioarrhost` |
| `NATS_ENABLED` | `false` |

Assuntos de eventos entre serviços

- `ioarrhost.hosting.module.created`
- `ioarrhost.hosting.tool.version-released`
- `ioarrhost.gateway.route.publish.requested`

Consumidor — `python -m apps.common.events.worker`.

## Fluxos do GitHub

O monorrepositório executa [Component CI](../../.github/workflows/components.yml). As seguintes definições da pasta `.github/workflows/` do componente descrevem as verificações autónomas.

- [CI Django IoARRHost](.github/workflows/ci.yml) — Linux, macOS, Windows · Python 3.12–3.14 · verificação de migrações, testes, cobertura e compilação (`coverage.xml`).
- [SonarCloud](.github/workflows/sonarcloud.yml) — Ubuntu, Python 3.14, `SonarSource/sonarqube-scan-action`, [`sonar-project.properties`](sonar-project.properties).
- [Validate APISIX Routes](.github/workflows/apisix-routes-validate.yml) — validar o JSON e as rotas principais, IoARRIoT e IoARRData.
- [Validate Hosting Manifests](.github/workflows/hosting-manifests-validate.yml) — verificar manifestos, rotas do APISIX, análises do Renovate e etiquetas estritas para `production_ready=true`.
- [Pre-commit](.github/workflows/pre-commit.yml) — `uv run pre-commit run --all-files --show-diff-on-failure` (Ruff `--select ALL`, `ruff-format`).

Estes comandos são executados numa máquina isolada de integração contínua. A opção `--system` instala os pacotes no ambiente Python dessa máquina.

```bash
uv pip install --system -r requirements.txt
uv pip install --system -e .
uv pip install --system coverage
uv run python manage.py makemigrations --check --dry-run
DJANGO_SETTINGS_MODULE=ioarrhost.settings.test uv run coverage run manage.py test tests --verbosity 2
uv run coverage report --fail-under=80
uv run coverage xml -o coverage.xml
```

### Automatização de dependências

- [Dependabot](.github/dependabot.yml) — semanal (Python, Rust, Go, Docker Compose, GitHub Actions). `runtime-risk` — pip da raiz, Compose e Actions.
- [Renovate](.github/workflows/renovate.yml) — as expressões regulares detetam imagens Docker em `manifests/modules/*.json` (`smartappli-ghcr`, `public-image`). Aprove as versões principais no Dependency Dashboard. Para permissões e ativações prefira `secrets.RENOVATE_TOKEN` com `github.token` como alternativa.
- [`manifests/repositories/ioarr.json`](manifests/repositories/ioarr.json) — fixa a origem pelo SHA do commit Git.
- As etiquetas implícitas, `latest` e `local-placeholder` exigem `production_ready=false`. Em produção utilize uma etiqueta de versão explícita ou um hash.

## Visibilidade dos conjuntos de dados

Inicie sessão em `/hosting/manage/`. As entradas têm de estar ativas (`enabled=true`) e atribuídas diretamente (`dataset.users`) ou por grupo (`dataset.groups`). Os superutilizadores veem todas as entradas ativas. A API aplica as mesmas restrições às contas sem estatuto de pessoal. O pessoal vê todas as entradas e pode editar o catálogo.

- Filtros — `enabled`, `module_slug`, `search`, `ordering`.
- Apenas pessoal — `user_id`, `group_id`, ACL `user_ids`, `group_ids`.
- A escrita exige estatuto de pessoal ou um token administrativo equivalente.

As listas regulam apenas a visibilidade do catálogo. O [IoARRData](../IoARRData/README.pt.md) verifica o seu próprio grupo de administração para os eventos GPS e Sensor de todo o serviço, independentemente do conjunto, objeto observado ou linha.

### Criar uma identidade OIDC estável

As ACL diretas utilizam uma chave local estável derivada de `issuer + sub`. O campo alterável `preferred_username` é ignorado. O atributo `groups` pode corresponder a grupos Django existentes. Um token de serviço estático mantém o seu `username` técnico e não vê entradas sem identidade ou grupo local correspondente.

Após `python manage.py migrate`, um superutilizador ou um token de `IOARRHOST_ADMIN_API_TOKENS` pode enviar este pedido sem segredos.

`POST /api/iam/oidc-identities/`

```json
{
  "issuer": "https://identity.example.com/realms/ioarr",
  "subject": "248289761001",
  "display_name": "Ada Operator",
  "email": "ada@example.com"
}
```

O valor de `issuer` deve coincidir exatamente com `IOARRHOST_OIDC_ISSUER`. Use HTTPS canónico com esquema e servidor em minúsculas, sem credenciais, consulta, fragmento, segmentos de ponto ou ponto duplo nem porta 443 explícita. Uma configuração ausente, inválida ou diferente devolve `400`. O sujeito não pode estar vazio nem ter espaços nas extremidades.

A API calcula `oidc:<sha256(issuer + NUL + sub)>` e associa a chave a um `User` técnico do Django sem estatuto de pessoal, privilégios de superutilizador ou palavra-passe utilizável. Rejeita campos adicionais, incluindo a chave calculada, palavras-passe e tokens OIDC.

- `201` — `created=true`, `user_id`, `acl_username`.
- `200` — `created=false`. Apenas `display_name` e `email` podem mudar. Verifique `metadata_updated`.
- `409` — chave local ocupada ou ligação incoerente.
- `GET /api/iam/oidc-identities/` — identidades e etiquetas legíveis (`Cache-Control: no-store`).

Adicione o `user_id` recebido a `user_ids` num `PATCH` do conjunto de dados com o ETag atual em `If-Match`. `GET /api/iam/users/` inclui um campo legível `oidc_identity` que admite valores nulos. A API de utilizadores devolve `409` ao alterar o nome ou privilégios, definir uma palavra-passe ou eliminar a conta técnica.

`oidc_identity` → `display_name`, `email`, `issuer`, `subject`, `label`.

### Eliminar uma identidade OIDC

`DELETE /api/iam/oidc-identities/{id}/` · `Cache-Control: no-store`

Só os superutilizadores podem invocar esta rota. Envie o pedido sem corpo. A API bloqueia a identidade e o utilizador. Uma ACL direta, grupo, permissão ou ligação incorreta à conta esperada sem palavra-passe nem privilégios impede a eliminação com `409`. Caso contrário ambos os registos são eliminados atomicamente (`204`). Repetir o pedido devolve `404`.

`iam.oidc_acl_identity.deprovisioned` — apenas identificadores locais, chave opaca da ACL e autor da ação. Nunca inclui o `subject` original.

### Revisões e auditoria dos dados

O detalhe inclui `revision`, `updated_at` e um ETag forte. Envie-o em `If-Match` para `PATCH`, `PUT` e `DELETE`. O IoARRInterface pede confirmação antes da eliminação. Etiquetas em falta, inválidas e desatualizadas devolvem respetivamente `428`, `400` e `412`. Se a etiqueta estiver desatualizada, a resposta inclui o ETag e a revisão atuais. Só uma correspondência exata elimina a entrada (`204`).

Com o Core NATS ativo, as criações, alterações e eliminações tentam emitir `hosting.dataset.*` com autor e revisão. A configuração base do Kubernetes usa `NATS_ENABLED=false`. Estas notificações de desenvolvimento não têm fila de saída transacional nem confirmação persistente. A [entrada em produção](../../docs/production-readiness.md) exige um registo de auditoria persistente associado ao autor e ao pedido, com provas de recuperação.
