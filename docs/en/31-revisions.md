# Lab 2 · Diagnose an edit conflict

[ArchiDEAL](README.md) · [Français](../fr/31-revisions.md) · **English** · [Deutsch](../de/31-revisions.md) · [Nederlands](../nl/31-revisions.md) · [Español](../es/31-revisions.md) · [Português](../pt/31-revisions.md)

[Interactive lab](../index.html#en/31-revisions)

An operator sends an authorised, valid PATCH. Each row represents a different device.

## 1. Experiment

Predict the HTTP code. Compare the current revision with the quoted `If-Match` value.

```mermaid
flowchart TD
  A[PATCH] --> D{"Revision = If-Match?"}
  D --> M["Match · write"]
  D --> C["Conflict · reload"]
```

| Case | Revision / If-Match |
| --- | --- |
| A | `1 / "1"` |
| B | `2 / "1"` |
| C | `2 / "3"` |

Open lab 2 in the offline lab. Predict each result before checking it and note the rule you used.

## 2. Worked solution

**A → 200 · B → 412 · C → 412**

Only A matches. B is stale and C anticipates a future revision. The server requires equality and preserves data on conflict.

## 3. Further practice

Write a message for the other operator. Offer to reload the record before merging edits.

[Register a device without losing an edit](11-registry.md)

---

← [Lab 1 · How many readings?](30-replay.md) · [ArchiDEAL](README.md) · [Lab 3 · Restore a version](32-storage.md) →
