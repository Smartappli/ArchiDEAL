# Workshop · Accept a field station

[IoARR](README.md) · [Français](../fr/20-field.md) · **English** · [Deutsch](../de/20-field.md) · [Nederlands](../nl/20-field.md) · [Español](../es/20-field.md) · [Português](../pt/20-field.md)

**A · 60 min** — You’ve just installed B17 in the field. The connection drops and the station sends its GPS position again. Before the research team uses the data, show them how you know whether the position was counted twice.

## Preparation · 10 min

In pairs start A and record the commit, port and UTC time. One publishes, the other predicts and verifies reads.

## Experiment · 25 min

[Register a device without losing an edit](11-registry.md) · [Publish a location and a temperature](12-events.md) · [Lab 1 · How many readings?](30-replay.md) · [Lab 2 · Diagnose an edit conflict](31-revisions.md)

Create a practice device and simulate an edit conflict. Publish both readings with the MQTT tutorial ID. Record the two identifiers separately. Registry and ingestion are independent checks.

## Peer review · 15 min

Swap roles. Before replaying the GPS event, predict how many rows you’ll see. Compare MQTT and Kafka topics, HTTP responses and row counts. If a colleague shows you a 200 response from the home page, which measurement can they prove was saved?

## Deliverable · 10 min

Submit a before/after table with three publishes, two readings and the 412 conflict. Retire the test record and run `make down`.

| Criterion | Points |
| --- | --- |
| Reproducible result with version and environment | 4 |
| Verifiable evidence without credentials | 3 |
| Cause explained, limitations and cleanup | 3 |

---

← [Integrate a GPS source over HTTP](16-http.md) · [IoARR](README.md) · [Workshop · Investigate a silent camera](21-streaming.md) →
