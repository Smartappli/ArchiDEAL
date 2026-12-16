# Cópia de segurança e recuperação

[IoARR](README.md) · [Français](../fr/41-recovery.md) · [English](../en/41-recovery.md) · [Deutsch](../de/41-recovery.md) · [Nederlands](../nl/41-recovery.md) · [Español](../es/41-recovery.md) · **Português**

Quantos minutos de medições pode perder? Quanto tempo pode a equipa esperar até voltar ao trabalho? A primeira resposta define a perda de dados aceitável (RPO) e a segunda, o tempo de recuperação pretendido (RTO). Registe as horas em UTC para comparar o teste com os objetivos do Kubernetes.

| Serviço | RPO | RTO | Prova |
| --- | --- | --- | --- |
| PostgreSQL | 5 min | 60 min | Restauro para um instante, revisões e retiradas verificadas |
| Kafka | 5 min | 2 h | Partições, permissões e offsets |
| MQTT | 15 min | 60 min | Reconexão e sessão persistente |
| etcd | 1 h | 30 min | Instantâneo e inventário de rotas |
| Valkey | 15 min | 30 min | Leitura, escrita e nova sessão |

## Ordem de restauro isolado

```mermaid
flowchart TD
  A["Suspender escritas"] --> B["DNS · KMS · OIDC"]
  B --> C[PostgreSQL] --> D[Kafka] --> E[MQTT]
  E --> F["Valkey · etcd"] --> G["Controladores Kubernetes"]
  G --> H["Serviços e rotas"]
  H --> I["Validar e reabrir por fases"]
```

1. Isole a origem das escritas para evitar dois locais ativos. Guarde cópias, offsets, inventários e registos antes das alterações.

2. Restaure isoladamente. Compare identificadores guardados e eventos reenviados. Verifique separadamente rotas dinâmicas do IoARRHost, sessões e permissões.

3. Antes de reabrir teste uma leitura e uma escrita controlada. Registe perda e duração. Exercite o restauro mensalmente e a recuperação regional trimestralmente.

**B · RustFS** — Copie versões, metadados e marcadores de eliminação para fora do servidor. Guarde os ficheiros referenciados pelo savepoint Flink. Teste o reinício a partir da cópia isolada.

[Workshop · Decidir quando retomar o serviço](22-recovery.md) · [Exercício 6 · Escolher um ponto de recuperação](35-release.md)

---

← [Parâmetros, versões e comandos](40-config.md) · [IoARR](README.md) · [Diagnóstico por sintoma](42-troubleshooting.md) →
