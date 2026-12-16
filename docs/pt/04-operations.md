# Monitorizar do navegador ao PostgreSQL

[IoARR](README.md) · [Français](../fr/04-operations.md) · [English](../en/04-operations.md) · [Deutsch](../de/04-operations.md) · [Nederlands](../nl/04-operations.md) · [Español](../es/04-operations.md) · **Português**

A página abre depressa, mas a B17 ainda mostra a temperatura de ontem. Comece por verificar quando foi feita a última medição. A tabela indica a equipa que pode ajudar a localizar a causa do atraso.

## Objetivos móveis de 30 dias

| Indicador | Meta | Responsável |
| --- | --- | --- |
| Disponibilidade APISIX | 99.9 % | Plataforma |
| Latência API | p95 < 750 ms | Plataforma |
| Entrega MQTT → Kafka | 99.9 % | Ingestão |
| Primeira escrita | p95 < 60 s | Dados |
| Idade do atraso Kafka | p95 < 60 s | Dados |
| Rejeições | < 0.5 % | Contratos |

Calibre estas metas em pré-produção. Separe o tráfego sintético. Os reinícios repõem os contadores e os reenvios podem aumentar entregas sem acrescentar medições.

## Ordem de investigação

```mermaid
flowchart TD
  X["Erro de leitura"] --> A["Ingress · OIDC · APISIX"]
  Y["Medição ausente"] --> B["MQTT · Kafka"]
  B --> C["Rejeições e relógios"]
  C --> D["Consumidor e base de dados"]
  A --> Z["Verificar a leitura final"]
  D --> Z
```

1. `apisix_http_status` · Divida 5xx pela soma de 2xx, 3xx e 5xx. Consumo rápido a 7,2 % em 5 min e 1 h, lento a 0,75 % em 1 e 24 h.

2. `ioarriot_bridge_received_total` / `ioarriot_bridge_forwarded_total` · Compare os dois contadores no mesmo intervalo. Verifique os brokers antes de reiniciar a ponte.

3. `ioarrdata_consumer_event_age_seconds` · Verifique hora de origem, atraso por partição e falhas de inserção. Guarde intervalo UTC, versão e leitura após correção.

[Exercício 4 · Calcular um orçamento de erros](33-budget.md) · [Exercício 5 · Medir a atualidade dos dados](34-lag.md) · [Diagnóstico por sintoma](42-troubleshooting.md)

---

← [Acesso, rotas e isolamento](03-access.md) · [IoARR](README.md) · [Preparar uma decisão de entrada em serviço](05-production.md) →
