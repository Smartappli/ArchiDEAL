# Retrieve an earlier object version

[IoARR](README.md) · [Français](../fr/13-rustfs.md) · **English** · [Deutsch](../de/13-rustfs.md) · [Nederlands](../nl/13-rustfs.md) · [Español](../es/13-rustfs.md) · [Português](../pt/13-rustfs.md)

**B · 15 min** — A processing job replaces an image. Can you still retrieve the original version? Run the test from the repository root with Bash, OpenSSL and Docker. It creates its own keys and volumes and removes the test volumes when it finishes.

```bash
cd components/IoARRIoT
bash scripts/smoke-rustfs.sh
```

```mermaid
flowchart LR
  A["S3 client"] --> H["HAProxy · rustfs:9000"]
  H --> N1[(rustfs1)]
  H --> N2[(rustfs2)]
  H --> N3[(rustfs3)]
  H --> N4[(rustfs4)]
  P[Prometheus] --> X["Metrics · 8405"]
  X --> H
```

## Read the test as an experiment

| Step | Expected observation |
| --- | --- |
| `rustfs-init` | 8 buckets, 6 versioned |
| `put-object` × 2 | Same key, two distinct version IDs |
| `get-object --version-id` | `first` |
| `get-object` | `second` |

The test key is `media-derived/test.txt`. In `scripts/smoke-rustfs.sh`, locate the first ID saved before the second upload. Success ends with `RustFS S3 bucket and object version checks passed.`

## Inspect the four nodes

For persistent volumes, prepare the local file in step 1 of the Flink tutorial. Run both blocks from `components/IoARRIoT` in one terminal.

```bash
iot() { docker compose -f docker-compose.yml -f docker-compose.dev.yml "$@"; }
iot up -d --wait rustfs
iot run --rm --no-deps -T rustfs-init
iot ps
curl -fsS http://127.0.0.1:9000/health/ready
```

```bash
iot exec -T rustfs wget -qO- http://127.0.0.1:8405/metrics \
  | grep '^haproxy_server_status{' | grep 'state="UP"'
```

Each `UP` series should read 1. Open `http://127.0.0.1:9001/rustfs/console/` with the local keys. All four volumes share a host. Losing the host affects all of them.

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml down
```

[Trace a Flink job to storage](14-stream.md) · [Lab 3 · Restore a version](32-storage.md)

---

← [Publish a location and a temperature](12-events.md) · [IoARR](README.md) · [Trace a Flink job to storage](14-stream.md) →
