# Workshop · Decide when to resume service

[ArchiDEAL](README.md) · [Français](../fr/22-recovery.md) · **English** · [Deutsch](../de/22-recovery.md) · [Nederlands](../nl/22-recovery.md) · [Español](../es/22-recovery.md) · [Português](../pt/22-recovery.md)

**C · 60 min** — Tabletop exercise without cluster access. At 10:00 UTC the primary region becomes unavailable.

## Preparation · 10 min

Assign an incident lead, data owner and observer. Supply verified copies of PostgreSQL at 09:57, Kafka at 09:51 and etcd at 09:20.

## Experiment · 25 min

[Inspect Kubernetes without deploying](15-render.md) · [Lab 4 · Calculate an error budget](33-budget.md) · [Lab 6 · Select a recovery point](35-release.md) · [Backup and recovery](41-recovery.md)

Estimate potential loss per service. Sketch the write freeze, isolated restore and reconciliation of Kafka offsets with persisted rows.

## Peer review · 15 min

The observer reports HTTP 200 from the UI. Hold recovery. Kafka trails by nine minutes against a five-minute limit. Seek a newer copy and quantify missing events.

## Deliverable · 10 min

Write a timestamped decision with gaps, missing checks, approver and next review time.

| Criterion | Points |
| --- | --- |
| Reproducible result with version and environment | 4 |
| Verifiable evidence without credentials | 3 |
| Cause explained, limitations and cleanup | 3 |

---

← [Workshop · Investigate a silent camera](21-streaming.md) · [ArchiDEAL](README.md) · [Lab 1 · How many readings?](30-replay.md) →
