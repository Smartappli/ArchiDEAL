# Monitor from browser to PostgreSQL

[IoARR](README.md) · [Français](../fr/04-operations.md) · **English** · [Deutsch](../de/04-operations.md) · [Nederlands](../nl/04-operations.md) · [Español](../es/04-operations.md) · [Português](../pt/04-operations.md)

The page loads quickly, but B17 still shows yesterday’s temperature. Start by checking the age of the last reading. The table shows which team can help you trace the delay.

## Rolling 30-day objectives

| Indicator | Target | Owner |
| --- | --- | --- |
| APISIX availability | 99.9 % | Platform |
| API latency | p95 < 750 ms | Platform |
| MQTT → Kafka delivery | 99.9 % | Ingestion |
| First write | p95 < 60 s | Data |
| Kafka lag age | p95 < 60 s | Data |
| Rejections | < 0.5 % | Contracts |

Calibrate these targets in staging. Separate synthetic traffic. Restarts reset counters and retransmissions can increase deliveries without adding a reading.

## Investigation order

```mermaid
flowchart TD
  X["Read failure"] --> A["Ingress · OIDC · APISIX"]
  Y["Missing reading"] --> B["MQTT · Kafka"]
  B --> C["Rejections and clocks"]
  C --> D["Consumer and database"]
  A --> Z["Verify the final read"]
  D --> Z
```

1. `apisix_http_status` · Divide 5xx by 2xx, 3xx and 5xx combined. Fast burn uses 7.2% over both 5 min and 1 h. Slow burn uses 0.75% over 1 h and 24 h.

2. `ioarriot_bridge_received_total` / `ioarriot_bridge_forwarded_total` · Compare both bridge counters over the same period. Check broker readiness before restarting the bridge.

3. `ioarrdata_consumer_event_age_seconds` · Check source time, per-partition lag and insert failures. Save the UTC interval and release ID with a successful read after correction.

[Lab 4 · Calculate an error budget](33-budget.md) · [Lab 5 · Measure freshness](34-lag.md) · [Troubleshoot by symptom](42-troubleshooting.md)

---

← [Access, routes and isolation](03-access.md) · [IoARR](README.md) · [Prepare a release decision](05-production.md) →
