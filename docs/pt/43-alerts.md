# Responder aos 25 alertas do Kubernetes

[IoARR](README.md) · [Français](../fr/43-alerts.md) · [English](../en/43-alerts.md) · [Deutsch](../de/43-alerts.md) · [Nederlands](../nl/43-alerts.md) · [Español](../es/43-alerts.md) · **Português**

Para encontrar um alerta na tabela, retire o prefixo `IoARR` do nome. A regra completa está em `deploy/kubernetes/base/observability.yaml`. Antes de intervir, registe os serviços afetados, a hora de início, a última versão que funcionava e o que mudou desde então.

| Alerta | Primeira verificação |
| --- | --- |
| `EdgeErrorBudgetFastBurn`, `EdgeErrorBudgetSlowBurn` | Compare as duas janelas e isole a rota com 5xx. |
| `EdgeLatencyHigh` | Separe tempo de rede e de serviço. |
| `APISIXUnavailable`, `OAuth2ProxyUnavailable` | Compare alvos Prometheus com pods prontos e teste o acesso. |
| `APISIXEtcdUnavailable` | Verifique quórum, cadeia TLS e rotas antes de publicar. |
| `RuntimeControllerUnavailable`, `RuntimeKubernetesBackendUnavailable`, `RuntimeWorkerUnavailable` | Verifique controlador, permissões da API e workers disponíveis. |
| `RuntimeOperationBacklogOld`, `RuntimeOperationBacklogHigh`, `RuntimeOperationStuck` | Localize a operação mais antiga e compare o estado pretendido com o observado antes de repetir. |
| `BridgeUnavailable`, `BridgeReplicaDegraded` | Verifique réplicas, MQTT e Kafka. |
| `BridgeDeliveryErrors`, `BridgeKafkaLatencyHigh` | Compare confirmações Kafka, ACL e capacidade dos brokers. |
| `BridgeDlqRatioHigh`, `ConsumerRejectedRatioHigh` | Analise rejeições anonimizadas por esquema e produtor. |
| `GPSConsumerUnavailable`, `SensorConsumerUnavailable`, `ConsumerNoAssignedCapacity` | Compare partições disponíveis e atribuídas ao grupo. |
| `ConsumerCommitFailure`, `ConsumerDatabaseErrors` | Distinga confirmação do offset e transação SQL. Preserve os offsets antes da recuperação. |
| `ConsumerFreshnessHigh`, `ConsumerInvalidEventClock` | Verifique UTC, desvio, atraso por partição e primeira inserção. |

Feche após teste funcional e normalização dos indicadores. Registe duração, perdas e responsável pelo acompanhamento.

[Monitorizar do navegador ao PostgreSQL](04-operations.md) · [Cópia de segurança e recuperação](41-recovery.md)

---

← [Diagnóstico por sintoma](42-troubleshooting.md) · [IoARR](README.md) →
