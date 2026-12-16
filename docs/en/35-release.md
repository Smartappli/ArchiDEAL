# Lab 6 · Select a recovery point

[ArchiDEAL](README.md) · [Français](../fr/35-release.md) · **English** · [Deutsch](../de/35-release.md) · [Nederlands](../nl/35-release.md) · [Español](../es/35-release.md) · [Português](../pt/35-release.md)

[Interactive lab](../index.html#en/35-release)

An outage occurs at 10:00 UTC. Within each scenario the latest verified PostgreSQL, Kafka and etcd copies share the given timestamp.

## 1. Experiment

How many services meet their recovery point objective (RPO)? PostgreSQL and Kafka allow 5 minutes, etcd 60.

```mermaid
flowchart LR
  C["Verified copy"] --> G
  G["Gap to compare with RPO"] --> F["10:00 UTC"]
```

| Case | Latest copy UTC |
| --- | --- |
| A | `09:56` |
| B | `09:42` |
| C | `08:59` |

Open lab 6 in the offline lab. Predict each result before checking it and note the rule you used.

## 2. Worked solution

**A → 3 · B → 1 · C → 0**

The gaps are 4, 18 and 61 minutes. Only etcd meets its RPO in B. Report all three breaches in C.

## 3. Further practice

Explain why a recent copy still needs a restore and consistency check before writes resume.

[Backup and recovery](41-recovery.md)

---

← [Lab 5 · Measure freshness](34-lag.md) · [ArchiDEAL](README.md) · [Settings, versions and commands](40-config.md) →
