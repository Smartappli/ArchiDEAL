# Exercício 3 · Recuperar uma versão

[ArchiDEAL](README.md) · [Français](../fr/32-storage.md) · [English](../en/32-storage.md) · [Deutsch](../de/32-storage.md) · [Nederlands](../nl/32-storage.md) · [Español](../es/32-storage.md) · **Português**

[Laboratório interativo](../index.html#pt/32-storage)

Uma chave de `media-derived` recebeu objetos de 120, 84 e 96 bytes. Chamamos V1, V2 e V3 às versões.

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

Abra o exercício 3 no laboratório offline. Preveja os resultados antes da verificação e anote a regra aplicada.

## 2. Resolução explicada

**A → 96 · B → 120 · C → 84**

Sem identificador lê-se V3. V1 e V2 continuam acessíveis por identificador. Verifique também o hash.

## 3. Para aprofundar

Recupere V1 noutra chave para conservar V3. Guarde uma cópia independente fora do servidor.

[Recuperar uma versão anterior de um objeto](13-rustfs.md)

---

← [Exercício 2 · Diagnosticar um conflito](31-revisions.md) · [ArchiDEAL](README.md) · [Exercício 4 · Calcular um orçamento de erros](33-budget.md) →
