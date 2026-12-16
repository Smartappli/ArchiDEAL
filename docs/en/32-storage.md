# Lab 3 · Restore a version

[IoARR](README.md) · [Français](../fr/32-storage.md) · **English** · [Deutsch](../de/32-storage.md) · [Nederlands](../nl/32-storage.md) · [Español](../es/32-storage.md) · [Português](../pt/32-storage.md)

[Interactive lab](../index.html#en/32-storage)

Your team uploaded three files to the same key in `media-derived`. V1 contains 120 bytes, V2 contains 84 and V3 contains 96. A colleague needs the first file again.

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

Circle the request you would use to recover the original. Would it change what the next reader sees?

## 2. Worked solution

**A → 96 · B → 120 · C → 84**

A plain GET returns the latest file, V3 (96 bytes). Requesting V1 retrieves the original 120 bytes. V2 returns 84 bytes. Before handing over the file, check its hash too.

## 3. Further practice

Plan a restore to a separate key to examine V1 without replacing V3. Keep an independent off-host copy.

[Retrieve an earlier object version](13-rustfs.md)

---

← [Lab 2 · Diagnose an edit conflict](31-revisions.md) · [IoARR](README.md) · [Lab 4 · Calculate an error budget](33-budget.md) →
