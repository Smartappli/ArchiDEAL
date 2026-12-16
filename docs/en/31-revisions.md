# Lab 2 · Diagnose an edit conflict

[IoARR](README.md) · [Français](../fr/31-revisions.md) · **English** · [Deutsch](../de/31-revisions.md) · [Nederlands](../nl/31-revisions.md) · [Español](../es/31-revisions.md) · [Português](../pt/31-revisions.md)

[Interactive lab](../index.html#en/31-revisions)

You’ve edited three device records. You have permission to change all three, and each PATCH request is valid. Did someone save a change while you were editing?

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

Pay particular attention to C. Would a revision ahead of the server’s count be safe to accept?

## 2. Worked solution

**A → 200 · B → 412 · C → 412**

A sends revision 1 while the record is still at 1. The server saves the edit and returns 200. B and C both target revision 2. Sending 1 or 3 returns 412 and leaves the record intact.

## 3. Further practice

Write a message for the other operator. Offer to reload the record before merging edits.

[Register a device without losing an edit](11-registry.md)

---

← [Lab 1 · How many readings?](30-replay.md) · [IoARR](README.md) · [Lab 3 · Restore a version](32-storage.md) →
