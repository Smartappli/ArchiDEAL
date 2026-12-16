# Workshop · Accept a field station

[ArchiDEAL](README.md) · [Français](../fr/20-field.md) · **English** · [Deutsch](../de/20-field.md) · [Nederlands](../nl/20-field.md) · [Español](../es/20-field.md) · [Português](../pt/20-field.md)

**A · 60 min** — A technician installs B17. An analyst must tell two deliveries of one measurement apart.

## Preparation · 10 min

In pairs start A and record the commit, port and UTC time. One publishes, the other predicts and verifies reads.

## Experiment · 25 min

[Register a device without losing an edit](11-registry.md) · [Publish a location and a temperature](12-events.md) · [Lab 1 · How many readings?](30-replay.md) · [Lab 2 · Diagnose an edit conflict](31-revisions.md)

Create a practice device and simulate an edit conflict. Publish both readings with the MQTT tutorial ID. Record the two identifiers separately. Registry and ingestion are independent checks.

## Peer review · 15 min

Swap roles. Replay GPS and compare MQTT topics, Kafka topics, HTTP responses and row counts. Explain why HTTP 200 on the home page is insufficient.

## Deliverable · 10 min

Submit a before/after table with three publishes, two readings and the 412 conflict. Retire the test record and run `make down`.

| Criterion | Points |
| --- | --- |
| Reproducible result with version and environment | 4 |
| Verifiable evidence without credentials | 3 |
| Cause explained, limitations and cleanup | 3 |

---

← [Integrate a GPS source over HTTP](16-http.md) · [ArchiDEAL](README.md) · [Workshop · Investigate a silent camera](21-streaming.md) →
