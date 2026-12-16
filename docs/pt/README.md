# IoARR · Guia de utilização e formação

**Internet of Animal Raising Research**

[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-IoARR-006451)](https://smartappli.github.io/IoARR/pt/) [![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![Architecture Smoke](https://github.com/Smartappli/IoARR/actions/workflows/architecture-smoke.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/architecture-smoke.yml) [![Security](https://github.com/Smartappli/IoARR/actions/workflows/security.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/security.yml) [![Production manifests](https://github.com/Smartappli/IoARR/actions/workflows/production-manifests.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/production-manifests.yml) [![Release images](https://github.com/Smartappli/IoARR/actions/workflows/release-images.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/release-images.yml)

[![PostgreSQL 19.0](https://img.shields.io/badge/PostgreSQL-19.0-336791)](../../compose.yaml) [![Kafka 4.4.0](https://img.shields.io/badge/Kafka-4.4.0-252F3E)](../../compose.yaml) [![APISIX 3.21.0](https://img.shields.io/badge/APISIX-3.21.0-D53742)](../../deploy/apisix-runtime/Dockerfile) [![Flink 2.2.2](https://img.shields.io/badge/Flink-2.2.2-B72860)](../../components/IoARRIoT/docker-compose.yml) [![RustFS 1.0.7](https://img.shields.io/badge/RustFS-1.0.7-007863)](../../components/IoARRIoT/docker-compose.yml) [![License AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-555E78)](../../LICENSE)

[Français](../fr/README.md) · [English](../en/README.md) · [Deutsch](../de/README.md) · [Nederlands](../nl/README.md) · [Español](../es/README.md) · **Português**

[Laboratório interativo](../index.html#pt/30-replay)

Às 9 h, a estação B17 envia a sua posição GPS e uma temperatura de 21,5 °C. A ligação falha e a B17 volta a enviar a posição. Quantas medições vai encontrar na base de dados, duas ou três? [Experimente no navegador](../index.html#pt/30-replay). Depois, pode acompanhar essas medições desde o MQTT até ao PostgreSQL no seu computador.

[GitHub Actions](https://github.com/Smartappli/IoARR/actions/workflows/components.yml?query=branch%3Amain) · Para ler offline selecione uma execução bem-sucedida, descarregue `IoARR-handbook`, extraia o ZIP e abra `index.html`.

## Por onde quer começar?

- **Conhecer o IoARR.** [Siga uma medição](01-architecture.md), [inicie os quatro componentes](10-start.md) e [registe uma estação](11-registry.md). A primeira criação das imagens pode demorar um pouco mais.
- **Verificar os dados.** [Envie duas medições](12-events.md), repita uma delas e [investigue por que motivo foi rejeitada uma mensagem da câmara](21-streaming.md).
- **Preparar a resposta a um incidente.** [Examine os recursos do Kubernetes localmente](15-render.md), [consulte os alertas](43-alerts.md) e [decida quando retomar as escritas](22-recovery.md). Todos os exercícios usam dados fictícios.

As ligações de idioma no topo de cada página abrem a mesma lição. Execute os blocos Bash na raiz do repositório, salvo indicação em contrário. Os tempos são estimativas e excluem as transferências.

## Manual

- [Que percurso faz uma medição de temperatura?](01-architecture.md)
- [Identidade, validação e persistência](02-contracts.md)
- [Acesso, rotas e isolamento](03-access.md)
- [Monitorizar do navegador ao PostgreSQL](04-operations.md)
- [Preparar uma decisão de entrada em serviço](05-production.md)
- [Utilizar a consola de operação](06-interface.md)

## Tutoriais guiados

- [Primeira sessão local](10-start.md)
- [Registar um dispositivo sem perder alterações](11-registry.md)
- [Publicar uma posição e uma temperatura](12-events.md)
- [Recuperar uma versão anterior de um objeto](13-rustfs.md)
- [Acompanhar uma tarefa Flink até ao armazenamento](14-stream.md)
- [Inspecionar o Kubernetes sem implementar](15-render.md)
- [Integrar uma fonte GPS por HTTP](16-http.md)

## Workshops em equipa

- [Workshop · Validar uma estação de campo](20-field.md)
- [Workshop · Investigar uma câmara sem dados](21-streaming.md)
- [Workshop · Decidir quando retomar o serviço](22-recovery.md)

## Exercícios com soluções

- [Exercício 1 · Quantas medições?](30-replay.md)
- [Exercício 2 · Diagnosticar um conflito](31-revisions.md)
- [Exercício 3 · Recuperar uma versão](32-storage.md)
- [Exercício 4 · Calcular um orçamento de erros](33-budget.md)
- [Exercício 5 · Medir a atualidade dos dados](34-lag.md)
- [Exercício 6 · Escolher um ponto de recuperação](35-release.md)

## Referência

- [Parâmetros, versões e comandos](40-config.md)
- [Cópia de segurança e recuperação](41-recovery.md)
- [Diagnóstico por sintoma](42-troubleshooting.md)
- [Responder aos 25 alertas do Kubernetes](43-alerts.md)

## Fontes técnicas

[IoARRIoT](../../components/IoARRIoT/README.pt.md) · [IoARRHost](../../components/IoARRHost/README.pt.md) · [IoARRData](../../components/IoARRData/README.pt.md) · [IoARRInterface](../../components/IoARRInterface/README.pt.md) · [Kubernetes](../../deploy/kubernetes/README.md)
