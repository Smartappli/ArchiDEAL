# Exercício 1 · Quantas medições?

[IoARR](README.md) · [Français](../fr/30-replay.md) · [English](../en/30-replay.md) · [Deutsch](../de/30-replay.md) · [Nederlands](../nl/30-replay.md) · [Español](../es/30-replay.md) · **Português**

[Laboratório interativo](../index.html#pt/30-replay)

A B17 perde a ligação e volta a enviar algumas medições. Cada letra representa um evento completo. Dois X contêm exatamente os mesmos dados. Y e Z correspondem a outras duas medições.

## 1. Experiência

Calcule as linhas guardadas em cada caso partindo de uma tabela vazia. Conte as entregas em separado.

```mermaid
flowchart LR
  X["Entrega"] --> K[Kafka]
  K --> D{"Já guardado?"}
  D --> Y["Sim · manter"]
  D --> N["Não · inserir"]
```

| Caso | Entregas MQTT |
| --- | --- |
| A | `X X` |
| B | `X Y X` |
| C | `Y X Y Z Y` |

Em cada linha, risque as repetições de cada letra.

## 2. Resolução explicada

**A → 1 · B → 2 · C → 3**

No caso A, X fica guardado uma só vez. Em B, recebe X, depois Y e de novo X. Ficam duas linhas. As cinco mensagens de C contêm três medições distintas, Y, X e Z.

## 3. Para aprofundar

Reenvie o evento GPS sem o reconstruir. Explique por que mudar apenas a hora altera o reenvio.

[Publicar uma posição e uma temperatura](12-events.md)

---

← [Workshop · Decidir quando retomar o serviço](22-recovery.md) · [IoARR](README.md) · [Exercício 2 · Diagnosticar um conflito](31-revisions.md) →
