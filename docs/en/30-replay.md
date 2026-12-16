# Lab 1 · How many readings?

[IoARR](README.md) · [Français](../fr/30-replay.md) · **English** · [Deutsch](../de/30-replay.md) · [Nederlands](../nl/30-replay.md) · [Español](../es/30-replay.md) · [Português](../pt/30-replay.md)

[Interactive lab](../index.html#en/30-replay)

B17 loses its connection and sends some readings again. Each letter stands for one complete event. Two Xs carry exactly the same data. Y and Z each carry different data.

## 1. Experiment

Calculate stored rows for each case starting with an empty table. Count deliveries separately.

```mermaid
flowchart LR
  X["Delivery"] --> K[Kafka]
  K --> D{"Already stored?"}
  D --> Y["Yes · keep"]
  D --> N["No · insert"]
```

| Case | MQTT deliveries |
| --- | --- |
| A | `X X` |
| B | `X Y X` |
| C | `Y X Y Z Y` |

For each row, cross out every occurrence of a letter after its first appearance.

## 2. Worked solution

**A → 1 · B → 2 · C → 3**

A stores X once. In B you receive X, Y, then X again, so the table contains two rows. In C the five messages contain three distinct readings, Y, X and Z.

## 3. Further practice

Replay the tutorial GPS event without rebuilding it. Explain why changing only the time breaks exact replay.

[Publish a location and a temperature](12-events.md)

---

← [Workshop · Decide when to resume service](22-recovery.md) · [IoARR](README.md) · [Lab 2 · Diagnose an edit conflict](31-revisions.md) →
