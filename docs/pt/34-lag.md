# Exercício 5 · Medir a atualidade dos dados

[ArchiDEAL](README.md) · [Français](../fr/34-lag.md) · [English](../en/34-lag.md) · [Deutsch](../de/34-lag.md) · [Nederlands](../nl/34-lag.md) · [Español](../es/34-lag.md) · **Português**

[Laboratório interativo](../index.html#pt/34-lag)

Os relógios estão sincronizados em UTC. As medições são do mesmo dia.

## 1. Experiência

Calcule a idade em segundos na primeira inserção.

```mermaid
sequenceDiagram
    participant S as Estação
    participant K as Kafka
    participant D as DEALData
    S->>K: Hora da medição
    K->>D: raw.sensor
    D->>D: Hora da primeira inserção
```

| Caso | Medição / inserção |
| --- | --- |
| A | `10:00:02 / 10:00:17` |
| B | `10:00:50 / 10:02:05` |
| C | `10:01:13 / 10:02:13` |

Abra o exercício 5 no laboratório offline. Preveja os resultados antes da verificação e anote a regra aplicada.

## 2. Resolução explicada

**A → 15 · B → 75 · C → 60**

B muda de minuto. C demora exatamente 60 segundos. A meta p95 é inferior a 60 segundos. Três amostras não representam 30 dias.

## 3. Para aprofundar

Se o valor for negativo, reveja a hora de origem e o desvio do relógio antes de investigar o Kafka.

[Monitorizar do navegador ao PostgreSQL](04-operations.md)

---

← [Exercício 4 · Calcular um orçamento de erros](33-budget.md) · [ArchiDEAL](README.md) · [Exercício 6 · Escolher um ponto de recuperação](35-release.md) →
