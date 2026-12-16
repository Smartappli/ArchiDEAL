# Lab 5 · Measure freshness

[IoARR](README.md) · [Français](../fr/34-lag.md) · **English** · [Deutsch](../de/34-lag.md) · [Nederlands](../nl/34-lag.md) · [Español](../es/34-lag.md) · [Português](../pt/34-lag.md)

[Interactive lab](../index.html#en/34-lag)

B17 recorded a temperature at 10:00:50. PostgreSQL stored it at 10:02:05. How long did it take? In all three cases the clocks use UTC and the two times fall on the same day.

## 1. Experiment

Calculate each reading’s age in seconds at first insertion.

```mermaid
sequenceDiagram
    participant S as Station
    participant K as Kafka
    participant D as IoARRData
    S->>K: Measurement time
    K->>D: raw.sensor
    D->>D: First insertion time
```

| Case | Reading / insertion |
| --- | --- |
| A | `10:00:02 / 10:00:17` |
| B | `10:00:50 / 10:02:05` |
| C | `10:01:13 / 10:02:13` |

If the seconds go back to zero, split the interval at the minute mark and add the parts.

## 2. Worked solution

**A → 15 · B → 75 · C → 60**

A takes 15 seconds. In B, count 10 seconds to the next minute, then 60, then 5. That gives 75 seconds. C takes exactly 60. The target for the 95th percentile is under 60 seconds. You need the full 30 days of data to assess it.

## 3. Further practice

For negative ages check the source timestamp and clock drift before investigating Kafka.

[Monitor from browser to PostgreSQL](04-operations.md)

---

← [Lab 4 · Calculate an error budget](33-budget.md) · [IoARR](README.md) · [Lab 6 · Select a recovery point](35-release.md) →
