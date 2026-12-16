# Exercício 2 · Diagnosticar um conflito

[IoARR](README.md) · [Français](../fr/31-revisions.md) · [English](../en/31-revisions.md) · [Deutsch](../de/31-revisions.md) · [Nederlands](../nl/31-revisions.md) · [Español](../es/31-revisions.md) · **Português**

[Laboratório interativo](../index.html#pt/31-revisions)

Alterou as fichas de três dispositivos. Tem autorização para as editar e cada pedido PATCH é válido. Alguém guardou uma alteração entretanto?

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

Repare no caso C. Seria seguro aceitar uma revisão que o servidor ainda não criou?

## 2. Resolução explicada

**A → 200 · B → 412 · C → 412**

Em A, envia 1 e a ficha continua na revisão 1. O servidor guarda a alteração e responde com 200. Em B e C, a revisão atual é a 2. Quer envie 1 ou 3, recebe o código 412 e a ficha fica intacta.

## 3. Para aprofundar

Redija um aviso. Proponha recarregar a ficha antes de combinar as alterações.

[Registar um dispositivo sem perder alterações](11-registry.md)

---

← [Exercício 1 · Quantas medições?](30-replay.md) · [IoARR](README.md) · [Exercício 3 · Recuperar uma versão](32-storage.md) →
