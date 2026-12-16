# Backup and recovery

[IoARR](README.md) · [Français](../fr/41-recovery.md) · **English** · [Deutsch](../de/41-recovery.md) · [Nederlands](../nl/41-recovery.md) · [Español](../es/41-recovery.md) · [Português](../pt/41-recovery.md)

How many minutes of readings could you lose? How long could the team wait before it can work again? The first answer gives the recovery point objective (RPO), the second the recovery time objective (RTO). Use UTC to compare the Kubernetes targets below with your test results.

| Service | RPO | RTO | Required evidence |
| --- | --- | --- | --- |
| PostgreSQL | 5 min | 60 min | Point-in-time restore, revisions and retirements verified |
| Kafka | 5 min | 2 h | Partitions, ACLs and consumer offsets |
| MQTT | 15 min | 60 min | Reconnect and persistent session |
| etcd | 1 h | 30 min | Snapshot and route inventory |
| Valkey | 15 min | 30 min | Read, write and new session |

## Isolated restore order

```mermaid
flowchart TD
  A["Freeze writes"] --> B["DNS · KMS · OIDC"]
  B --> C[PostgreSQL] --> D[Kafka] --> E[MQTT]
  E --> F["Valkey · etcd"] --> G["Kubernetes controllers"]
  G --> H["Services and routes"]
  H --> I["Validate then reopen gradually"]
```

1. Fence the original writer to avoid two active sites. Preserve copies, offsets, inventories and logs before any change.

2. Restore in isolation. Compare stored IDs with replayed events. Check dynamic IoARRHost routes, sessions and operator permissions separately.

3. Before reopening test a read and a controlled write. Document actual loss and duration. Practise restores monthly and regional recovery quarterly.

**B · RustFS** — Copy versions, metadata and delete markers off-host. Keep every file referenced by a Flink savepoint. Test restart from its isolated copy.

[Workshop · Decide when to resume service](22-recovery.md) · [Lab 6 · Select a recovery point](35-release.md)

---

← [Settings, versions and commands](40-config.md) · [IoARR](README.md) · [Troubleshoot by symptom](42-troubleshooting.md) →
