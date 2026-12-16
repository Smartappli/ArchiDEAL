# Workshop · Investigate a silent camera

[IoARR](README.md) · [Français](../fr/21-streaming.md) · **English** · [Deutsch](../de/21-streaming.md) · [Nederlands](../nl/21-streaming.md) · [Español](../es/21-streaming.md) · [Português](../pt/21-streaming.md)

**B · 60 min** — Temperatures keep arriving from B17, but the latest video is missing. A colleague suspects RustFS. Can you tell from the camera message whether the recording ever reached storage?

## Preparation · 10 min

Assign ingestion, processing and storage roles. Prepare B before the workshop and draw the expected path of each message.

## Experiment · 25 min

[Retrieve an earlier object version](13-rustfs.md) · [Trace a Flink job to storage](14-stream.md) · [Lab 3 · Restore a version](32-storage.md) · [Lab 5 · Measure freshness](34-lag.md)

Run the Flink test. Record missing fields in `dlq.events`, the sensor `source_event_id` and the last checkpoint path. Check all four `UP` series during the job.

## Peer review · 15 min

The rejection lists three missing fields, `bucket`, `format` and `object_key`. Ask the producer to supply them. Then ask the storage team to read the exact object back. What does that read confirm that a completed Flink checkpoint cannot?

## Deliverable · 10 min

Submit a timeline and a metadata example for the producer to fix. Preserve the original rejection and stop B.

| Criterion | Points |
| --- | --- |
| Reproducible result with version and environment | 4 |
| Verifiable evidence without credentials | 3 |
| Cause explained, limitations and cleanup | 3 |

---

← [Workshop · Accept a field station](20-field.md) · [IoARR](README.md) · [Workshop · Decide when to resume service](22-recovery.md) →
