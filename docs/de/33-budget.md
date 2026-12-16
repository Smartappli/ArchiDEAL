# Übung 4 · Fehlerbudget berechnen

[ArchiDEAL](README.md) · [Français](../fr/33-budget.md) · [English](../en/33-budget.md) · **Deutsch** · [Nederlands](../nl/33-budget.md) · [Español](../es/33-budget.md) · [Português](../pt/33-budget.md)

[Interaktives Labor](../index.html#de/33-budget)

Für 30 Tage gilt ein Ziel von 99,9 % fehlerfreien Anfragen. Zählen Sie 2xx, 3xx und 5xx.

## 1. Versuch

Wie viele weitere Fehler sind zulässig? Bei Überschreitung geben Sie null ein.

```mermaid
flowchart LR
  A["Gewertete Anfragen"] --> B["× 0.001"]
  B --> C["− 5xx"] --> R["Restbudget"]
```

| Fall | Gewertete Anfragen / 5xx |
| --- | --- |
| A | `10000 / 4` |
| B | `100000 / 73` |
| C | `50000 / 54` |

Öffnen Sie Übung 4 im Offline-Labor. Sagen Sie jedes Ergebnis voraus und notieren Sie die verwendete Regel.

## 2. Musterlösung

**A → 6 · B → 27 · C → 0**

Multiplizieren Sie die Gesamtzahl mit 0,001 und ziehen Sie Fehler ab. In C liegt die Fehlerzahl um vier über dem Budget von 50.

## 3. Vertiefung

Was bleibt unsichtbar? OIDC kann Anfragen vor APISIX blockieren. Ergänzen Sie einen separaten Anmeldetest.

[Überwachung vom Browser bis PostgreSQL](04-operations.md)

---

← [Übung 3 · Version wiederherstellen](32-storage.md) · [ArchiDEAL](README.md) · [Übung 5 · Aktualität messen](34-lag.md) →
