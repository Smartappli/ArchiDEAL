# Exercício 5 · Medir a atualidade dos dados

[IoARR](README.md) · [Français](../fr/34-lag.md) · [English](../en/34-lag.md) · [Deutsch](../de/34-lag.md) · [Nederlands](../nl/34-lag.md) · [Español](../es/34-lag.md) · **Português**

[Laboratório interativo](../index.html#pt/34-lag)

A B17 mediu a temperatura às 10:00:50. O PostgreSQL guardou a medição às 10:02:05. Quanto tempo passou? Os três casos referem-se ao mesmo dia e os relógios estão sincronizados em UTC.

## 1. Experiência

Calcule a idade em segundos na primeira inserção.

```mermaid
sequenceDiagram
    participant S as Estação
    participant K as Kafka
    participant D as IoARRData
    S->>K: Hora da medição
    K->>D: raw.sensor
    D->>D: Hora da primeira inserção
```

| Caso | Medição / inserção |
| --- | --- |
| A | `10:00:02 / 10:00:17` |
| B | `10:00:50 / 10:02:05` |
| C | `10:01:13 / 10:02:13` |

Quando a contagem dos segundos voltar a zero, divida o intervalo na passagem de cada minuto e some os segundos.

## 2. Resolução explicada

**A → 15 · B → 75 · C → 60**

Em A passam 15 segundos. Em B, conte 10 segundos até ao minuto seguinte, depois 60 e mais 5. São 75 segundos ao todo. Em C passam exatamente 60. O objetivo é manter o percentil 95 abaixo dos 60 segundos. Para o avaliar, precisa dos dados dos 30 dias.

## 3. Para aprofundar

Se o valor for negativo, reveja a hora de origem e o desvio do relógio antes de investigar o Kafka.

[Monitorizar do navegador ao PostgreSQL](04-operations.md)

---

← [Exercício 4 · Calcular um orçamento de erros](33-budget.md) · [IoARR](README.md) · [Exercício 6 · Escolher um ponto de recuperação](35-release.md) →
