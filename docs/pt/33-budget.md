# Exercício 4 · Calcular um orçamento de erros

[ArchiDEAL](README.md) · [Français](../fr/33-budget.md) · [English](../en/33-budget.md) · [Deutsch](../de/33-budget.md) · [Nederlands](../nl/33-budget.md) · [Español](../es/33-budget.md) · **Português**

[Laboratório interativo](../index.html#pt/33-budget)

A meta para 30 dias é 99,9 % dos pedidos elegíveis sem erros. Conte as respostas 2xx, 3xx e 5xx.

## 1. Experiência

Quantos erros adicionais cabem no orçamento? Se estiver esgotado, introduza zero.

```mermaid
flowchart LR
  A["Pedidos elegíveis"] --> B["× 0.001"]
  B --> C["− 5xx"] --> R["Orçamento restante"]
```

| Caso | Pedidos elegíveis / 5xx |
| --- | --- |
| A | `10000 / 4` |
| B | `100000 / 73` |
| C | `50000 / 54` |

Abra o exercício 4 no laboratório offline. Preveja os resultados antes da verificação e anote a regra aplicada.

## 2. Resolução explicada

**A → 6 · B → 27 · C → 0**

Multiplique o total por 0,001 e subtraia os erros. Em C o orçamento de 50 foi excedido em 4.

## 3. Para aprofundar

Que falha fica oculta? Uma falha OIDC pode bloquear pedidos antes do APISIX. Acrescente um teste de início de sessão.

[Monitorizar do navegador ao PostgreSQL](04-operations.md)

---

← [Exercício 3 · Recuperar uma versão](32-storage.md) · [ArchiDEAL](README.md) · [Exercício 5 · Medir a atualidade dos dados](34-lag.md) →
