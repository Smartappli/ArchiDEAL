# Lab 3 · Restore a version

[ArchiDEAL](README.md) · [Français](../fr/32-storage.md) · **English** · [Deutsch](../de/32-storage.md) · [Nederlands](../nl/32-storage.md) · [Español](../es/32-storage.md) · [Português](../pt/32-storage.md)

[Interactive lab](../index.html#en/32-storage)

One `media-derived` key received successive objects of 120, 84 and 96 bytes. Call the versions V1, V2, V3.

## 1. Experiment

Enter the byte count each read returns after all three writes.

```mermaid
flowchart LR
  K["Same S3 key"] --> V1["V1 · 120 B"]
  V1 --> V2["V2 · 84 B"] --> V3["V3 · 96 B"]
  V3 --> L["Current version"]
```

| Case | S3 read |
| --- | --- |
| A | `GET` |
| B | `GET versionId=V1` |
| C | `GET versionId=V2` |

Open lab 3 in the offline lab. Predict each result before checking it and note the rule you used.

## 2. Worked solution

**A → 96 · B → 120 · C → 84**

Without an ID you read V3. V1 and V2 remain addressable by ID. In practice check the data hash too.

## 3. Further practice

Plan a restore to a separate key to examine V1 without replacing V3. Keep an independent off-host copy.

[Retrieve an earlier object version](13-rustfs.md)

---

← [Lab 2 · Diagnose an edit conflict](31-revisions.md) · [ArchiDEAL](README.md) · [Lab 4 · Calculate an error budget](33-budget.md) →
