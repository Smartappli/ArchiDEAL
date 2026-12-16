# Exercício 1 · Quantas medições?

[ArchiDEAL](README.md) · [Français](../fr/30-replay.md) · [English](../en/30-replay.md) · [Deutsch](../de/30-replay.md) · [Nederlands](../nl/30-replay.md) · [Español](../es/30-replay.md) · **Português**

[Laboratório interativo](../index.html#pt/30-replay)

Um dispositivo reenvia após uma falha de ligação. Cada letra representa um evento. Letras iguais são idênticas e letras diferentes têm conteúdos distintos.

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

Abra o exercício 1 no laboratório offline. Preveja os resultados antes da verificação e anote a regra aplicada.

## 2. Resolução explicada

**A → 1 · B → 2 · C → 3**

Em B três entregas transportam dois eventos. O segundo X não cria uma linha. Em C, Z acrescenta uma medição apesar das repetições de Y.

## 3. Para aprofundar

Reenvie o evento GPS sem o reconstruir. Explique por que mudar apenas a hora altera o reenvio.

[Publicar uma posição e uma temperatura](12-events.md)

---

← [Workshop · Decidir quando retomar o serviço](22-recovery.md) · [ArchiDEAL](README.md) · [Exercício 2 · Diagnosticar um conflito](31-revisions.md) →
