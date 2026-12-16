# Exercício 6 · Escolher um ponto de recuperação

[IoARR](README.md) · [Français](../fr/35-release.md) · [English](../en/35-release.md) · [Deutsch](../de/35-release.md) · [Nederlands](../nl/35-release.md) · [Español](../es/35-release.md) · **Português**

[Laboratório interativo](../index.html#pt/35-release)

O serviço fica indisponível às 10:00 UTC. Em cada caso, dispõe de três cópias de segurança verificadas, uma do PostgreSQL, outra do Kafka e outra do etcd. As três têm a hora indicada nessa linha.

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

Calcule a diferença em minutos uma vez por linha. Compare-a com o limite de cada serviço e conte quantos o cumprem.

## 2. Resolução explicada

**A → 3 · B → 1 · C → 0**

Às 09:56 faltam 4 minutos para a falha e os três serviços cumprem o objetivo. Às 09:42 a diferença é de 18 minutos. Só o etcd cumpre o objetivo. Às 08:59 a diferença chega aos 61 minutos. Comunique o incumprimento dos três serviços.

## 3. Para aprofundar

Explique por que é preciso restaurar e verificar uma cópia recente antes de retomar as escritas.

[Cópia de segurança e recuperação](41-recovery.md)

---

← [Exercício 5 · Medir a atualidade dos dados](34-lag.md) · [IoARR](README.md) · [Parâmetros, versões e comandos](40-config.md) →
