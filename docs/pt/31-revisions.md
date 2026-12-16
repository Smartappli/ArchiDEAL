# Exercício 2 · Diagnosticar um conflito

[ArchiDEAL](README.md) · [Français](../fr/31-revisions.md) · [English](../en/31-revisions.md) · [Deutsch](../de/31-revisions.md) · [Nederlands](../nl/31-revisions.md) · [Español](../es/31-revisions.md) · **Português**

[Laboratório interativo](../index.html#pt/31-revisions)

Um operador envia um PATCH válido e autorizado. Cada linha representa um dispositivo diferente.

## 1. Experiência

Preveja o código HTTP. Compare a revisão atual com o valor entre aspas de `If-Match`.

```mermaid
flowchart TD
  A[PATCH] --> D{"Revisão = If-Match?"}
  D --> M["Igual · guardar"]
  D --> C["Conflito · reler"]
```

| Caso | Revisão / If-Match |
| --- | --- |
| A | `1 / "1"` |
| B | `2 / "1"` |
| C | `2 / "3"` |

Abra o exercício 2 no laboratório offline. Preveja os resultados antes da verificação e anote a regra aplicada.

## 2. Resolução explicada

**A → 200 · B → 412 · C → 412**

Apenas A coincide. B está desatualizado e C antecipa uma revisão futura. O servidor exige igualdade e conserva os dados em caso de conflito.

## 3. Para aprofundar

Redija um aviso. Proponha recarregar a ficha antes de combinar as alterações.

[Registar um dispositivo sem perder alterações](11-registry.md)

---

← [Exercício 1 · Quantas medições?](30-replay.md) · [ArchiDEAL](README.md) · [Exercício 3 · Recuperar uma versão](32-storage.md) →
