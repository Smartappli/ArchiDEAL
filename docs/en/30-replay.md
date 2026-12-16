# Lab 1 · How many readings?

[ArchiDEAL](README.md) · [Français](../fr/30-replay.md) · **English** · [Deutsch](../de/30-replay.md) · [Nederlands](../nl/30-replay.md) · [Español](../es/30-replay.md) · [Português](../pt/30-replay.md)

[Interactive lab](../index.html#en/30-replay)

A device retransmits after a disconnect. One letter stands for a complete event. Repeated letters are identical, and different letters have different payloads.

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

Open lab 1 in the offline lab. Predict each result before checking it and note the rule you used.

## 2. Worked solution

**A → 1 · B → 2 · C → 3**

In B three deliveries carry two events. The second X adds no row. In C, Z adds a reading despite repeated Y deliveries.

## 3. Further practice

Replay the tutorial GPS event without rebuilding it. Explain why changing only the time breaks exact replay.

[Publish a location and a temperature](12-events.md)

---

← [Workshop · Decide when to resume service](22-recovery.md) · [ArchiDEAL](README.md) · [Lab 2 · Diagnose an edit conflict](31-revisions.md) →
