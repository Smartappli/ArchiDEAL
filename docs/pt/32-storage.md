# Exercício 3 · Recuperar uma versão

[IoARR](README.md) · [Français](../fr/32-storage.md) · [English](../en/32-storage.md) · [Deutsch](../de/32-storage.md) · [Nederlands](../nl/32-storage.md) · [Español](../es/32-storage.md) · **Português**

[Laboratório interativo](../index.html#pt/32-storage)

A sua equipa guardou três ficheiros com a mesma chave em `media-derived`. A V1 ocupa 120 bytes, a V2 ocupa 84 e a V3 ocupa 96. Uma colega precisa de recuperar o primeiro ficheiro.

## 1. Experiência

Indique os bytes devolvidos em cada leitura após as três escritas.

```mermaid
flowchart LR
  K["Mesma chave S3"] --> V1["V1 · 120 B"]
  V1 --> V2["V2 · 84 B"] --> V3["V3 · 96 B"]
  V3 --> L["Versão atual"]
```

| Caso | Leitura S3 |
| --- | --- |
| A | `GET` |
| B | `GET versionId=V1` |
| C | `GET versionId=V2` |

Assinale o pedido que usaria para recuperar o original. A pessoa seguinte verá um ficheiro diferente?

## 2. Resolução explicada

**A → 96 · B → 120 · C → 84**

Um GET sem versão devolve o último ficheiro, a V3 com 96 bytes. Ao pedir a V1, recupera os 120 bytes originais. A V2 devolve 84 bytes. Verifique também o hash antes de entregar o ficheiro.

## 3. Para aprofundar

Recupere V1 noutra chave para conservar V3. Guarde uma cópia independente fora do servidor.

[Recuperar uma versão anterior de um objeto](13-rustfs.md)

---

← [Exercício 2 · Diagnosticar um conflito](31-revisions.md) · [IoARR](README.md) · [Exercício 4 · Calcular um orçamento de erros](33-budget.md) →
