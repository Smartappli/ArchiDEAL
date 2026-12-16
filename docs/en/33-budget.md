# Lab 4 · Calculate an error budget

[IoARR](README.md) · [Français](../fr/33-budget.md) · **English** · [Deutsch](../de/33-budget.md) · [Nederlands](../nl/33-budget.md) · [Español](../es/33-budget.md) · [Português](../pt/33-budget.md)

[Interactive lab](../index.html#en/33-budget)

You’re reviewing 30 days of APISIX traffic. The target is 99.9% successful requests. The first number counts all 2xx, 3xx and 5xx responses. The second counts just the 5xx errors.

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

Work out how many errors the target allows before you subtract the ones you’ve already seen.

## 2. Worked solution

**A → 6 · B → 27 · C → 0**

Allow one error per thousand requests. A has 10 available and has used 4, leaving 6. B has used 73 of 100, leaving 27. C has 54 errors against a limit of 50. That leaves zero and puts the team 4 over budget.

## 3. Further practice

Which outage is invisible here? An OIDC login failure can block requests before APISIX. Add a separate login check.

[Monitor from browser to PostgreSQL](04-operations.md)

---

← [Lab 3 · Restore a version](32-storage.md) · [IoARR](README.md) · [Lab 5 · Measure freshness](34-lag.md) →
