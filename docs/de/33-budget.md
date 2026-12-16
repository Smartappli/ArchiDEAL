# Übung 4 · Fehlerbudget berechnen

[IoARR](README.md) · [Français](../fr/33-budget.md) · [English](../en/33-budget.md) · **Deutsch** · [Nederlands](../nl/33-budget.md) · [Español](../es/33-budget.md) · [Português](../pt/33-budget.md)

[Interaktives Labor](../index.html#de/33-budget)

Sie werten 30 Tage APISIX-Verkehr aus. Das Ziel sind 99,9 % erfolgreiche Anfragen. Die erste Zahl umfasst alle Antworten der Klassen 2xx, 3xx und 5xx. Die zweite zählt nur die 5xx-Fehler.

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

Berechnen Sie zuerst die zulässige Fehlerzahl und ziehen Sie dann die beobachteten Fehler ab.

## 2. Musterlösung

**A → 6 · B → 27 · C → 0**

Pro tausend Anfragen ist ein Fehler zulässig. In A bleiben nach 4 von 10 Fehlern noch 6 übrig. In B sind es nach 73 von 100 noch 27. In C liegen 54 Fehler vor. Damit ist das Limit von 50 um 4 überschritten und es bleibt kein Spielraum.

## 3. Vertiefung

Was bleibt unsichtbar? OIDC kann Anfragen vor APISIX blockieren. Ergänzen Sie einen separaten Anmeldetest.

[Überwachung vom Browser bis PostgreSQL](04-operations.md)

---

← [Übung 3 · Version wiederherstellen](32-storage.md) · [IoARR](README.md) · [Übung 5 · Aktualität messen](34-lag.md) →
