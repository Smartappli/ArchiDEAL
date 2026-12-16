# Exercício 6 · Escolher um ponto de recuperação

[ArchiDEAL](README.md) · [Français](../fr/35-release.md) · [English](../en/35-release.md) · [Deutsch](../de/35-release.md) · [Nederlands](../nl/35-release.md) · [Español](../es/35-release.md) · **Português**

[Laboratório interativo](../index.html#pt/35-release)

Há uma falha às 10:00 UTC. Em cada caso as últimas cópias verificadas do PostgreSQL, Kafka e etcd têm a mesma hora.

## 1. Experiência

Quantos serviços cumprem o RPO? PostgreSQL e Kafka admitem 5 minutos e etcd 60.

```mermaid
flowchart LR
  C["Cópia verificada"] --> G
  G["Intervalo a comparar com o RPO"] --> F["10:00 UTC"]
```

| Caso | Última cópia UTC |
| --- | --- |
| A | `09:56` |
| B | `09:42` |
| C | `08:59` |

Abra o exercício 6 no laboratório offline. Preveja os resultados antes da verificação e anote a regra aplicada.

## 2. Resolução explicada

**A → 3 · B → 1 · C → 0**

Os intervalos são 4, 18 e 61 minutos. Em B só o etcd cumpre o RPO. Em C comunique os três incumprimentos.

## 3. Para aprofundar

Explique por que é preciso restaurar e verificar uma cópia recente antes de retomar as escritas.

[Cópia de segurança e recuperação](41-recovery.md)

---

← [Exercício 5 · Medir a atualidade dos dados](34-lag.md) · [ArchiDEAL](README.md) · [Parâmetros, versões e comandos](40-config.md) →
