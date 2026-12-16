# IoARRInterface

[English](README.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Nederlands](README.nl.md) · [Español](README.es.md) · **Português**

[![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![GitHub Pages](https://img.shields.io/badge/docs-IoARR-006451)](https://smartappli.github.io/IoARR/)

[IoARR](../../README.pt.md) · [Manual](https://smartappli.github.io/IoARR/pt/) · [Exercícios interativos](https://smartappli.github.io/IoARR/lab.html#pt/31-revisions)

No IoARRInterface pode localizar uma estação, acompanhar uma instalação ou procurar um conjunto de dados. A consola envia cada pedido ao módulo que gere esses dados. A lista seguinte indica qual é a API responsável por cada tarefa.

- [IoARRHost](../IoARRHost/README.pt.md) — catálogo de aplicações, metadados de versão imutáveis, reconciliação assíncrona no Kubernetes, rotas do APISIX e verificações de estado.
- [IoARRIoT](../IoARRIoT/README.pt.md) — dispositivos, telemetria e operações na periferia da rede.
- [IoARRData](../IoARRData/README.pt.md) — ingestão, catalogação e rastreabilidade dos dados.
- [IoARRInterface](../../docs/pt/06-interface.md) — navegação entre as operações disponíveis em cada API.

## Tecnologias

A consola utiliza Vite, React e TypeScript. Uma única folha de estilos global adapta a apresentação ao tamanho do ecrã.

## Desenvolvimento local

Execute os seguintes comandos em `components/IoARRInterface`.

```bash
npm install
npm run dev
```

Abra [http://127.0.0.1:5173](http://127.0.0.1:5173).

## Testes e integração contínua

```bash
npm run typecheck
npm run test:unit
npm run test:integration
npm run test:coverage
npm run build
```

Os testes unitários abrangem as sondas, o cliente de API da mesma origem, as falhas de autenticação e a normalização dos erros. Os testes de integração apresentam a consola React com respostas controladas dos três serviços. Verificam a navegação, a leitura e a escrita sem expor tokens Bearer ao código do navegador.

Após a compilação, inicie o servidor de pré-visualização na porta `4173`.

```bash
npm run preview -- --host 127.0.0.1
```

Noutro terminal, ative o ambiente virtual de Python e execute o Selenium. O GitHub Actions também verifica os tipos, os testes e a compilação nos pedidos de integração e nos envios para `main`.

```bash
python -m pip install -r requirements-e2e.txt
npm run test:selenium
```

## Serviços locais dos módulos

Configure cada módulo de acordo com o respetivo README. A partir de `components/IoARRInterface`, execute cada par de comandos numa janela separada do PowerShell. Se uma API parar, a consola continua disponível e assinala a respetiva sonda como desligada.

```powershell
Set-Location ../IoARRHost
docker compose up

Set-Location ../IoARRIoT
docker compose -f docker-compose.yml -f docker-compose.dev.yml up management-console

Set-Location ../IoARRData
docker compose up core gps sensor
```

## Configuração das API

Por predefinição, o servidor de desenvolvimento do Vite encaminha estes caminhos.

```text
/ioarrhost       -> http://127.0.0.1:8000
/ioarriot        -> http://127.0.0.1:8090
/ioarrdata/core  -> http://127.0.0.1:7000
/ioarrdata/gps   -> http://127.0.0.1:7001
/ioarrdata/sensor -> http://127.0.0.1:7002
```

Crie o ficheiro `.env.local` apenas se os serviços forem executados noutro local.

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

Valores predefinidos · [`src/config/moduleRegistry.ts`](src/config/moduleRegistry.ts) · [`vite.config.ts`](vite.config.ts)

Os pedidos autenticados utilizam a sessão do operador na mesma origem. Em produção, o oauth2-proxy e o APISIX convertem a sessão HttpOnly num token Bearer. O IoARRHost, o IoARRIoT e os três serviços do IoARRData validam o token antes de verificarem os perfis de acesso. **Nunca guarde tokens em `VITE_*`.** O Vite inclui estes valores no código público.

A autenticação Basic do Nginx protege um URL de pré-produção sem fornecer uma identidade OIDC ou perfis dos módulos. Num VPS apenas com Basic Auth, as sondas públicas funcionam, mas as aplicações, os conjuntos de dados, os metadados científicos, os eventos e a gestão de identidades devolvem `401`. Configure [OIDC e oauth2-proxy](../../docs/pt/03-access.md) antes de permitir alterações externas. Nunca partilhe um token de administrador entre navegadores.

## Funcionalidades disponíveis

### Navegação e dispositivos

A página inicial apresenta o IoARRHost, o IoARRIoT e o IoARRData. O menu lateral abre espaços de trabalho que pode partilhar através de `#/modules/{module}/{area}`. A seleção mantém-se ao recarregar, avançar ou recuar. A consola verifica as cinco API e distingue carregamento, resultados vazios, modo de leitura, sessão expirada e erro de API.

O IoARRIoT guarda o registo dos dispositivos, aplica alterações condicionais à configuração e pede confirmação antes da desativação definitiva. O servidor gere a pesquisa e a paginação limitada em `/ioarriot/api/devices`. As alterações utilizam ETags fortes de revisão.

### Aplicações, implementações e rotas

Crie aplicações no IoARRHost. A alteração dos metadados e a publicação de versões utilizam o ETag forte apresentado. Em caso de `412`, os campos mantêm os valores até recarregar e verificar a revisão atual. A publicação fixa os metadados. A implementação exige um pedido separado com a versão e o ambiente.

Implementar, configurar, dimensionar, iniciar, parar, reiniciar e retirar uma implementação exige ETags fortes e chaves de idempotência únicas. A consola separa o estado pretendido do observado e consulta as operações em fila até a reconciliação confirmar o resultado.

Cada componente apresenta o estado, as políticas de dimensionamento e excertos limitados dos registos. Configure variáveis de ambiente não confidenciais e referências lógicas que o servidor resolve. O navegador nunca recolhe segredos, caminhos do cofre, nomes de Secrets do Kubernetes ou tokens Bearer.

Os metadados das rotas são apenas de leitura. Pré-visualize a rota do APISIX com `dry_run` e confirme a publicação com o ETag forte da pré-visualização em `If-Match`. As pré-visualizações alteradas ou de outro módulo são recusadas. Os módulos desativados bloqueiam ambas as ações.

### Conjuntos de dados e observações científicas

No espaço do IoARRData, o pessoal autorizado gere o catálogo do IoARRHost e as listas de acesso através de `/ioarrhost/api/hosting/dataset-principals/`. Pode criar, editar e confirmar eliminações. Editar e eliminar exige o ETag apresentado em `If-Match`. Só os superutilizadores do IoARRHost podem registar o emissor e o sujeito OIDC. O formulário nunca pede credenciais, segredos do cliente, chaves de API ou tokens.

As listas regulam apenas a visibilidade no catálogo do IoARRHost. O IoARRData verifica separadamente o acesso do pessoal e dos administradores aos eventos de todo o serviço, independentemente do conjunto ou da linha.

- **Experiências** — O pessoal pode criar, consultar, alterar e eliminar experiências associadas ao UUID de um projeto existente e a uma lista validada de UUID de objetos observados.
- **Sensores** — O pessoal gere os metadados dos sensores genéricos e GPS. Medições, posições ou ligações a objetos observados impedem a eliminação.
- **GPS / Sensor** — As 20 observações mais recentes são apenas de leitura. Com `summary=true`, a API omite `payload` e `metadata`.

### Limites e preparação para produção

A demonstração simula métricas e fluxos de trabalho. As API fornecem o estado real, dispositivos, aplicações, implementações, rotas, conjuntos de dados, experiências, sensores, GPS e permissões. Os domínios próprios, quotas por inquilino, mapas, importação e recolha em massa, regras de retenção e encaminhamento, rastreabilidade, provas de auditoria, faturação e suporte aguardam API estáveis.

Os testes de desenvolvimento não bastam para autorizar a produção. Cumpra os [critérios de entrada em produção](../../docs/production-readiness.md), incluindo a associação de perfis OIDC, TLS, segredos externos na porta de entrada, bases persistentes com cópias de segurança, auditoria e limites de pedidos.
