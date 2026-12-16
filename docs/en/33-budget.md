# Lab 4 · Calculate an error budget

[ArchiDEAL](README.md) · [Français](../fr/33-budget.md) · **English** · [Deutsch](../de/33-budget.md) · [Nederlands](../nl/33-budget.md) · [Español](../es/33-budget.md) · [Português](../pt/33-budget.md)

[Interactive lab](../index.html#en/33-budget)

Over 30 days APISIX targets 99.9% successful eligible requests. Count 2xx, 3xx and 5xx responses.

## 1. Experiment

How many more errors fit the budget? Enter zero if already over budget.

```mermaid
flowchart LR
  A["Eligible requests"] --> B["× 0.001"]
  B --> C["− 5xx"] --> R["Remaining budget"]
```

| Case | Eligible requests / 5xx |
| --- | --- |
| A | `10000 / 4` |
| B | `100000 / 73` |
| C | `50000 / 54` |

Open lab 4 in the offline lab. Predict each result before checking it and note the rule you used.

## 2. Worked solution

**A → 6 · B → 27 · C → 0**

Multiply the total by 0.001 and subtract errors. In C the budget of 50 is exceeded by 4.

## 3. Further practice

Which outage is invisible here? An OIDC login failure can block requests before APISIX. Add a separate login check.

[Monitor from browser to PostgreSQL](04-operations.md)

---

← [Lab 3 · Restore a version](32-storage.md) · [ArchiDEAL](README.md) · [Lab 5 · Measure freshness](34-lag.md) →
