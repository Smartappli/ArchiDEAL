# Lab 6 · Select a recovery point

[IoARR](README.md) · [Français](../fr/35-release.md) · **English** · [Deutsch](../de/35-release.md) · [Nederlands](../nl/35-release.md) · [Español](../es/35-release.md) · [Português](../pt/35-release.md)

[Interactive lab](../index.html#en/35-release)

The site goes offline at 10:00 UTC. In each case you have three verified backups, one each for PostgreSQL, Kafka and etcd. All three have the time shown in that row.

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

Work out the gap in minutes once per row. Compare it with each service’s limit before counting the services.

## 2. Worked solution

**A → 3 · B → 1 · C → 0**

At 09:56 the gap is 4 minutes, so all three services meet their targets. At 09:42 the gap is 18 minutes. Only etcd is within its limit. At 08:59 the gap is 61 minutes, so report a breach for all three.

## 3. Further practice

Explain why a recent copy still needs a restore and consistency check before writes resume.

[Backup and recovery](41-recovery.md)

---

← [Lab 5 · Measure freshness](34-lag.md) · [IoARR](README.md) · [Settings, versions and commands](40-config.md) →
