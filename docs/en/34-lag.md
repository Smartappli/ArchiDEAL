# Lab 5 · Measure freshness

[ArchiDEAL](README.md) · [Français](../fr/34-lag.md) · **English** · [Deutsch](../de/34-lag.md) · [Nederlands](../nl/34-lag.md) · [Español](../es/34-lag.md) · [Português](../pt/34-lag.md)

[Interactive lab](../index.html#en/34-lag)

Clocks are synchronised to UTC. The three readings belong to one day.

## 1. Experiment

Calculate each reading’s age in seconds at first insertion.

```mermaid
sequenceDiagram
    participant S as Station
    participant K as Kafka
    participant D as DEALData
    S->>K: Measurement time
    K->>D: raw.sensor
    D->>D: First insertion time
```

| Case | Reading / insertion |
| --- | --- |
| A | `10:00:02 / 10:00:17` |
| B | `10:00:50 / 10:02:05` |
| C | `10:01:13 / 10:02:13` |

Open lab 5 in the offline lab. Predict each result before checking it and note the rule you used.

## 2. Worked solution

**A → 15 · B → 75 · C → 60**

B crosses a minute boundary. C takes exactly 60 seconds. The p95 target is strictly below 60 seconds. Three readings cannot establish a 30-day result.

## 3. Further practice

For negative ages check the source timestamp and clock drift before investigating Kafka.

[Monitor from browser to PostgreSQL](04-operations.md)

---

← [Lab 4 · Calculate an error budget](33-budget.md) · [ArchiDEAL](README.md) · [Lab 6 · Select a recovery point](35-release.md) →
