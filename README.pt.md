# IoARR · Internet of Animal Raising Research

[English](README.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Nederlands](README.nl.md) · [Español](README.es.md) · **Português**

[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-IoARR-006451)](https://smartappli.github.io/IoARR/) [![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![Architecture Smoke](https://github.com/Smartappli/IoARR/actions/workflows/architecture-smoke.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/architecture-smoke.yml) [![Security](https://github.com/Smartappli/IoARR/actions/workflows/security.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/security.yml) [![Production manifests](https://github.com/Smartappli/IoARR/actions/workflows/production-manifests.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/production-manifests.yml) [![Release images](https://github.com/Smartappli/IoARR/actions/workflows/release-images.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/release-images.yml)

[![PostgreSQL 19.0](https://img.shields.io/badge/PostgreSQL-19.0-336791)](compose.yaml) [![Kafka 4.4.0](https://img.shields.io/badge/Kafka-4.4.0-252F3E)](compose.yaml) [![APISIX 3.21.0](https://img.shields.io/badge/APISIX-3.21.0-D53742)](deploy/apisix-runtime/Dockerfile) [![Flink 2.2.2](https://img.shields.io/badge/Flink-2.2.2-B72860)](components/IoARRIoT/docker-compose.yml) [![RustFS 1.0.7](https://img.shields.io/badge/RustFS-1.0.7-007863)](components/IoARRIoT/docker-compose.yml) [![License AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-555E78)](LICENSE)

Com o IoARR, as equipas de investigação em produção animal podem acompanhar uma medição desde o terreno até à base de dados. O [IoARRIoT](components/IoARRIoT/README.pt.md) recebe as mensagens MQTT e o [IoARRData](components/IoARRData/README.pt.md) guarda as medições. Abra o [IoARRInterface](components/IoARRInterface/README.pt.md) para consultar a ficha de um dispositivo ou os módulos do catálogo do [IoARRHost](components/IoARRHost/README.pt.md).

Uma estação de monitorização envia a sua posição e uma temperatura de **21,5 °C**. Quando recupera a ligação, volta a enviar a mesma posição. **Quantas medições deve o PostgreSQL guardar?** [Experimente o primeiro exercício](https://smartappli.github.io/IoARR/lab.html#pt/30-replay) ou [publique as mensagens num ambiente local](docs/pt/12-events.md).

## Começar no navegador

O [manual online](https://smartappli.github.io/IoARR/pt/) inclui sete tutoriais, três workshops de uma hora e seis [exercícios interativos](https://smartappli.github.io/IoARR/lab.html#pt/30-replay). Os 18 casos têm correção imediata. Pode mudar de idioma sem perder as respostas. Descarregue o seu caderno em formato Markdown antes de recarregar a página ou de fechar o separador.

| Manual online | Exercícios interativos | Tutorial | Workshop | Markdown |
| --- | --- | --- | --- | --- |
| [English](https://smartappli.github.io/IoARR/en/) | [Interactive labs](https://smartappli.github.io/IoARR/lab.html#en/30-replay) | [First visit](docs/en/10-start.md) | [Field workshop](docs/en/20-field.md) | [EN](docs/en/README.md) |
| [Français](https://smartappli.github.io/IoARR/fr/) | [TP interactifs](https://smartappli.github.io/IoARR/lab.html#fr/30-replay) | [Première visite](docs/fr/10-start.md) | [Atelier terrain](docs/fr/20-field.md) | [FR](docs/fr/README.md) |
| [Deutsch](https://smartappli.github.io/IoARR/de/) | [Interaktive Übungen](https://smartappli.github.io/IoARR/lab.html#de/30-replay) | [Einstieg](docs/de/10-start.md) | [Feldworkshop](docs/de/20-field.md) | [DE](docs/de/README.md) |
| [Nederlands](https://smartappli.github.io/IoARR/nl/) | [Interactieve practica](https://smartappli.github.io/IoARR/lab.html#nl/30-replay) | [Eerste bezoek](docs/nl/10-start.md) | [Veldworkshop](docs/nl/20-field.md) | [NL](docs/nl/README.md) |
| [Español](https://smartappli.github.io/IoARR/es/) | [Prácticas interactivas](https://smartappli.github.io/IoARR/lab.html#es/30-replay) | [Primera visita](docs/es/10-start.md) | [Taller de campo](docs/es/20-field.md) | [ES](docs/es/README.md) |
| [Português](https://smartappli.github.io/IoARR/pt/) | [Exercícios interativos](https://smartappli.github.io/IoARR/lab.html#pt/30-replay) | [Primeira visita](docs/pt/10-start.md) | [Workshop de campo](docs/pt/20-field.md) | [PT](docs/pt/README.md) |

### Trabalhar sem ligação à Internet

Abra a última execução bem-sucedida de [Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml?query=branch%3Amain) e descarregue o artefacto `IoARR-handbook`. Extraia todo o conteúdo do ficheiro e abra `index.html`. O pacote inclui as seis versões linguísticas, os diagramas e os exercícios. O GitHub pode pedir-lhe que inicie sessão para descarregar o ficheiro.

Se já tiver uma cópia local do repositório, abra [`docs/index.html`](docs/index.html#pt/30-replay) no navegador. Também pode ler as [fichas de exercícios](docs/pt/README.md) sem JavaScript.

## Escolher um ambiente

```mermaid
flowchart LR
  D["Estação B17"] --> M[VerneMQ] --> B[IoARRIoT]
  B --> K[Kafka] --> C[IoARRData] --> P[(PostgreSQL 19)]
  O["Operador"] --> G[APISIX]
  G --> U[IoARRInterface]
  G --> H[IoARRHost]
  G --> R["Registo do IoARRIoT"]
  G --> C
```

| Objetivo | Ambiente e resultado esperado |
| --- | --- |
| [Acompanhar uma medição](docs/pt/10-start.md) | **A · Ambiente compacto** em [compose.yaml](compose.yaml). Aceda aos quatro componentes através do APISIX e confirme que os serviços GPS e Sensor guardam as medições. |
| [Processar um fluxo de dados](docs/pt/14-stream.md) | **B · IoARRIoT** em [components/IoARRIoT](components/IoARRIoT/README.pt.md). Acompanhe os eventos do Kafka, analise as mensagens rejeitadas e verifique os pontos de controlo do Flink no [RustFS](docs/pt/13-rustfs.md). |
| [Avaliar o ambiente de produção](docs/pt/15-render.md) | **C · Kubernetes** em [deploy/kubernetes](deploy/kubernetes/README.md). Gere os manifestos, verifique os limites da rede e registe os resultados dos testes de recuperação. |

## Iniciar o ambiente compacto localmente

Execute estes comandos na raiz do repositório com Bash, Docker Compose v2 ou posterior, Python 3.12 ou posterior, PyYAML, Make e OpenSSL. Siga o [guia de instalação](docs/pt/10-start.md) para preparar o Python. O script de arranque preserva o ficheiro `.env` caso já exista.

```bash
test -f .env || make bootstrap
make config
make validate
make up
make ps
make smoke
```

Abra a [consola local](http://127.0.0.1:8080/). O parâmetro `IOARR_HTTP_PORT` em `.env` define a porta. O teste verifica as revisões do dispositivo, a rejeição de escritas desatualizadas, a leitura autorizada das medições e o reenvio de um evento GPS. A última linha deve conter `IoARR end-to-end smoke test passed`.

```bash
make logs
# Ctrl+C
make down
```

Os volumes são preservados quando os serviços param. Use o ambiente compacto para desenvolvimento. O ambiente privado de Kubernetes destina-se aos operadores de uma única organização e está sujeito aos [critérios de entrada em produção](docs/production-readiness.md). A imagem do TimescaleDB no ambiente B utiliza uma versão de desenvolvimento para PostgreSQL 19.

## Para saber mais

- [Manual, tutoriais, workshops e procedimentos operacionais](docs/README.md)
- [Contratos e responsabilidades](docs/architecture.md) · [Origem dos componentes](sources.lock.json) · [Verificação de versões](docs/supply-chain.md)
- [Monitorização](docs/pt/04-operations.md) · [Recuperação](docs/pt/41-recovery.md) · [Resolução de problemas](docs/pt/42-troubleshooting.md)
- [Atualização de um VPS de desenvolvimento](deploy/vps/README.md)

O repositório e os quatro componentes são distribuídos ao abrigo da licença [AGPL-3.0](LICENSE). As dependências de terceiros mantêm as respetivas licenças.
