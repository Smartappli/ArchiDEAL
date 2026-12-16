# ArchiDEAL · Guia de utilização e formação

[![Component CI](https://github.com/Smartappli/ArchiDEAL/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/ArchiDEAL/actions/workflows/components.yml) [![Architecture Smoke](https://github.com/Smartappli/ArchiDEAL/actions/workflows/architecture-smoke.yml/badge.svg?branch=main)](https://github.com/Smartappli/ArchiDEAL/actions/workflows/architecture-smoke.yml) [![Security](https://github.com/Smartappli/ArchiDEAL/actions/workflows/security.yml/badge.svg?branch=main)](https://github.com/Smartappli/ArchiDEAL/actions/workflows/security.yml) [![Production manifests](https://github.com/Smartappli/ArchiDEAL/actions/workflows/production-manifests.yml/badge.svg?branch=main)](https://github.com/Smartappli/ArchiDEAL/actions/workflows/production-manifests.yml) [![Release images](https://github.com/Smartappli/ArchiDEAL/actions/workflows/release-images.yml/badge.svg?branch=main)](https://github.com/Smartappli/ArchiDEAL/actions/workflows/release-images.yml)

[![PostgreSQL 19.0](https://img.shields.io/badge/PostgreSQL-19.0-336791)](../../compose.yaml) [![Kafka 4.4.0](https://img.shields.io/badge/Kafka-4.4.0-252F3E)](../../compose.yaml) [![APISIX 3.21.0](https://img.shields.io/badge/APISIX-3.21.0-D53742)](../../deploy/apisix-runtime/Dockerfile) [![Flink 2.2.2](https://img.shields.io/badge/Flink-2.2.2-B72860)](../../components/DEALIoT/docker-compose.yml) [![RustFS 1.0.7](https://img.shields.io/badge/RustFS-1.0.7-007863)](../../components/DEALIoT/docker-compose.yml) [![License AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-555E78)](../../LICENSE)

[Français](../fr/README.md) · [English](../en/README.md) · [Deutsch](../de/README.md) · [Nederlands](../nl/README.md) · [Español](../es/README.md) · **Português**

[Laboratório interativo](../index.html#pt/30-replay)

O ArchiDEAL liga dispositivos MQTT a serviços de dados e a uma interface web. Uma estação fictícia envia a posição GPS e a temperatura. Acompanhe uma medição desde o sensor até à consulta no PostgreSQL.

[GitHub Actions](https://github.com/Smartappli/ArchiDEAL/actions/workflows/components.yml?query=branch%3Amain) · Para ler offline selecione uma execução bem-sucedida, descarregue `ArchiDEAL-handbook`, extraia o ZIP e abra `index.html`.

## Percursos recomendados

- **Primeira utilização** · Leia o capítulo sobre arquitetura, inicie o ambiente compacto e registe uma estação. Reserve tempo para a primeira compilação das imagens.
- **Integração** · Publique as duas medições, verifique o reenvio e investigue os erros de contrato no DEALIoT.
- **Operações** · Gere os manifestos do Kubernetes localmente, atribua os alertas e realize o workshop de recuperação. Todos os exercícios usam dados fictícios.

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

[DEALIoT](../../components/DEALIoT/README.md) · [DEALHost](../../components/DEALHost/README.md) · [DEALData](../../components/DEALData/README.md) · [DEALInterface](../../components/DEALInterface/README.md) · [Kubernetes](../../deploy/kubernetes/README.md)
