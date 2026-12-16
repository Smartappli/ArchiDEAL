# Troubleshoot by symptom

[IoARR](README.md) · [Français](../fr/42-troubleshooting.md) · **English** · [Deutsch](../de/42-troubleshooting.md) · [Nederlands](../nl/42-troubleshooting.md) · [Español](../es/42-troubleshooting.md) · [Português](../pt/42-troubleshooting.md)

Pick one reading that went missing. Write down its identifier, the environment, the service and the time in UTC. Find the first error in that time window. Remove secrets, cookies and personal data before sharing a log excerpt.

```bash
docker compose config --services
docker compose ps --all
docker compose logs --tail 50 --timestamps apisix mqtt-kafka-bridge
```

| Symptom | Check and action |
| --- | --- |
| A · `.env already exists` | Keep the file. Compare variable names and run `make config`. |
| A · `Exited (0)` | For `apisix-bootstrap` and `kafka-init` verify success in logs. These jobs terminate normally. |
| A · `502 / 503` | Check upstream service, DNS and path prefix. Read `docker compose logs --tail 60 apisix`. |
| A · `403` | Identify the route and role. A protected collection should reject anonymous reads. |
| A · `412` | Reload the revision, compare content and merge manually. |
| B · `AccessDenied` | Check both RustFS keys, system clock and signed host. Distinguish API 9000 from console 9001. |
| B · `completed = 0` | Wait for both TaskManagers. Check `rustfs-init`, bucket availability and the latest exception. |
| C · `NO-GO` | Record missing evidence and its owner. Reverify the affected signed release. |

## Reproduce and close

Repeat the original scenario and compare the same reading before and after the fix. Keep the commit, results and test limitations. An empty queue after restart cannot establish delivery.

[First local session](10-start.md) · [Trace a Flink job to storage](14-stream.md) · [Monitor from browser to PostgreSQL](04-operations.md)

---

← [Backup and recovery](41-recovery.md) · [IoARR](README.md) · [Respond to the 25 Kubernetes alerts](43-alerts.md) →
