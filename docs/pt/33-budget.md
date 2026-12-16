# Exercício 4 · Calcular um orçamento de erros

[IoARR](README.md) · [Français](../fr/33-budget.md) · [English](../en/33-budget.md) · [Deutsch](../de/33-budget.md) · [Nederlands](../nl/33-budget.md) · [Español](../es/33-budget.md) · **Português**

[Laboratório interativo](../index.html#pt/33-budget)

Está a analisar 30 dias de tráfego do APISIX. O objetivo é que 99,9 % dos pedidos considerados tenham êxito. O primeiro número inclui as respostas 2xx, 3xx e 5xx. O segundo conta apenas os erros 5xx.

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

Calcule primeiro quantos erros são admissíveis e subtraia os que já observou.

## 2. Resolução explicada

**A → 6 · B → 27 · C → 0**

Admite-se um erro por cada mil pedidos. Em A, depois de 4 erros, restam 6 dos 10 permitidos. Em B, após 73 erros, restam 27 de 100. Em C, os 54 erros excedem em 4 o limite de 50. A margem restante é zero.

## 3. Para aprofundar

Que falha fica oculta? Uma falha OIDC pode bloquear pedidos antes do APISIX. Acrescente um teste de início de sessão.

[Monitorizar do navegador ao PostgreSQL](04-operations.md)

---

← [Exercício 3 · Recuperar uma versão](32-storage.md) · [IoARR](README.md) · [Exercício 5 · Medir a atualidade dos dados](34-lag.md) →
