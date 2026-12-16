# Prepare a release decision

[IoARR](README.md) · [Français](../fr/05-production.md) · **English** · [Deutsch](../de/05-production.md) · [Nederlands](../nl/05-production.md) · [Español](../es/05-production.md) · [Português](../pt/05-production.md)

**C** · You are reviewing a release for a single organisation. Check that the Kubernetes design spans at least three zones and that the external data services can withstand a failure. Use the checks below to decide what evidence is still missing. A live deployment needs separate approval.

```mermaid
flowchart LR
  O["Operator"] --> T[Ingress TLS]
  T --> X[oauth2-proxy]
  X <--> I[OIDC]
  X --> G[APISIX]
  G --> S["Private services"]
  S --> D["PostgreSQL · Kafka · MQTT · Valkey"]
  G --> E[etcd]
  M["Secret manager"] --> P[External Secrets Operator] --> S
```

## 1. Check boundaries

- Verify TLS, issuer, audience and OIDC groups. Test anonymous access, read and administration separately. Restrict APISIX data-plane access to oauth2-proxy. Keep the Admin API private.
- Kafka · 3 brokers, RF=3, min ISR=2, SASL_SSL. MQTT · 3 nodes, TLS and topic ACLs. PostgreSQL · `verify-full`, WAL archive and tested restore. Valkey and etcd · authenticated TLS.

## 2. Prove image origin

Collect the signed manifest, Sigstore bundle, software bills of materials (SBOMs), build attestations and scan reports. Check image digests, commit and policy hash. For APISIX include the Wolfi base and rebuilt SAML module.

For a release owner with the evidence available. Point `values` to the reviewed file, `release_dir` to the manifest directory and `evidence_dir` to the extracted evidence.

```bash
make production-verify \
  PRODUCTION_VALUES="$values" \
  PRODUCTION_RELEASE_MANIFEST="$release_dir/release-manifest.json" \
  PRODUCTION_RELEASE_BUNDLE="$release_dir/release-manifest.sigstore.json" \
  PRODUCTION_RELEASE_EVIDENCE_DIR="$evidence_dir"
```

## 3. Decide

Hold release if evidence is missing, a metric lacks an owner, a supplier exception is unapproved or recovery remains unproven. Record approver, release, zone-loss tests and decision. Deployment and rollback commands are outside the exercises.

[Inspect Kubernetes without deploying](15-render.md) · [Workshop · Decide when to resume service](22-recovery.md) · [Backup and recovery](41-recovery.md)

---

← [Monitor from browser to PostgreSQL](04-operations.md) · [IoARR](README.md) · [Use the operator console](06-interface.md) →
