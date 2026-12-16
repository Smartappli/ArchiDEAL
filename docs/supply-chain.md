# Production supply-chain contract

[ArchiDEAL](README.md) · [Français](fr/05-production.md) · [English](en/05-production.md) · [Deutsch](de/05-production.md) · [Nederlands](nl/05-production.md) · [Español](es/05-production.md) · [Português](pt/05-production.md)

ArchiDEAL builds and signs all ten images in the Kubernetes values file, including the APISIX
gateway and OAuth2 Proxy. Production promotion verifies their immutable digests against one signed release.

## Trust root

`deploy/kubernetes/supply-chain-policy.yaml` is the reviewed allowlist. It fixes the GitHub
repository, release workflow path, main-branch ref, Sigstore issuer and certificate identity, plus
the only accepted repository for every image value key. The signed manifest contains the SHA-256
of this policy. Run deployment tooling from a clean Git worktree whose `HEAD` is the manifest
revision; a dirty checkout, different commit or different policy fails verification, including
during rollback.

The release workflow signs with GitHub Actions workload identity. It uses no long-lived signing
key. Production verification permits only:

- issuer `https://token.actions.githubusercontent.com`;
- identity
  `https://github.com/Smartappli/ArchiDEAL/.github/workflows/release-images.yml@refs/heads/main`.

Cosign verification also requires the certificate's GitHub repository, ref, workflow SHA and
trigger claims to equal the signed manifest; matching only the issuer is insufficient.

Branch protection must require Component CI, Architecture Smoke, Production manifests and Security
on the exact commit before it reaches `main`. The release workflow is not a substitute for those
required checks.

## Upstream inputs

### APISIX gateway

ArchiDEAL builds `ghcr.io/smartappli/archideal-apisix` in two stages. The official
`apache/apisix:3.21.0-ubuntu` image supplies APISIX, OpenResty, Brotli and the launcher.
The runtime uses `cgr.dev/chainguard/wolfi-base` with its own signed system packages,
including libraries for YAML, TLS and XML. The build recompiles the API7 SAML module
from its checksum-pinned 0.2.7 archive for Wolfi XMLSec and verifies that LuaJIT can
load it. The gateway runs under UID/GID `636:636`.

The final filesystem omits Apache's example TLS key and certificate and the OpenResty
documentation containing a sample private key. At startup the gateway creates a fallback
TLS pair in its writable APISIX runtime directory, with a private key readable only by the
gateway user. Each new instance generates its own pair. APISIX uses the existing pair
on restart. Configured SNI certificates continue to serve their domains. The wrapper
then starts the official entrypoint.

Compose builds the same Dockerfile for the end-to-end gateway tests. The release workflow checks
the official tag against the base digest recorded in `deploy/kubernetes/supply-chain-policy.yaml`.
It runs `apisix version` as UID/GID `636:636` on the **built image**, scans that digest and signs it
along with its SBOM and provenance. The provenance records both image digests, the SAML
archive checksum and the ArchiDEAL commit. When updating APISIX, review the Apache release, update the Dockerfile and policy together,
and confirm that the rendered Kubernetes values use the signed **ArchiDEAL** digest.

### OAuth2 Proxy

ArchiDEAL builds `ghcr.io/smartappli/archideal-oauth2-proxy` from the official v7.15.6 source.
The workflow resolves the upstream Git tag to its commit and verifies the official runtime digest
in `deploy/kubernetes/upstream-images.json`. The Dockerfile checks the source archive's SHA-256,
applies `go-dependencies.patch` to the Go module files, verifies the downloaded modules and builds
with Go 1.27.5. The patch updates `golang.org/x/net` to v0.65.0 and `golang.org/x/crypto` to v0.61.0.
The final image replaces the official binary and inherits the upstream entrypoint and CA certificates.

The workflow runs the published digest as UID/GID `65532:65532` and records its application
version, Go version and support for the 36 Kubernetes authentication, cookie and session flags.
The signed provenance identifies the upstream commit, source archive, Go builder and runtime base.

The **Watch official OAuth2 Proxy releases** workflow checks the publisher's latest stable
release daily at 06:23 UTC and can also be run manually from Actions. It maintains one review
issue when a newer tag is available. If maintainers close the issue, the workflow waits for
another stable version before reopening it. Once the reviewed pin catches up, it closes any
open review. To adopt a release, update the source release and registry digest in the pin file,
update the Dockerfile's source commit, archive checksum, version and base, then refresh or retire
the dependency patch and run the release checks.

For each first-party digest the workflow additionally produces BuildKit `mode=max` provenance, a
normalized SLSA provenance predicate, a CycloneDX SBOM, a blocking Trivy SARIF result, a keyless
image signature and signed `cyclonedx` plus `slsaprovenance1` attestations. Detached Sigstore
bundles for the image signature and both attestations are retained as archival copies in the
evidence package as well as uploaded to the registry.

After publication, the runner pulls the Linux/amd64 image by its immutable GHCR digest. It retries
while registry manifests and layers become available. Trivy uses that local image for both the
vulnerability report and the SBOM. GitHub Code Scanning receives findings of every
severity from that report. A second conversion of the same report supplies the signed promotion
evidence and exits with an error on any HIGH or CRITICAL finding, including those without a fix.

Cosign v3 does not expose a local `--bundle` input on image `verify` or
`verify-attestation`; its source also marks detached-bundle verification for image signatures as
not implemented. Consequently, the promotion gate verifies the exact digest's signature and
attestations from the live registry and transparency log. The signed manifest authenticates the
SHA-256 bytes of each archived bundle, but the current gate does not replay their cryptography and
the evidence tar alone is not an offline image-verification proof. Keep registry artifacts under a
retention policy. If a future Cosign version adds this capability, bind each exact bundle to its
corresponding verification command before claiming offline verification.

## Durable release evidence

After all ten matrix entries pass, the workflow:

1. derives a stable, execution-unique lowercase DNS-label `releaseId` from the commit SHA, workflow
   run ID and run attempt, then hashes every SBOM, SARIF, provenance,
   registry-tag proof and runtime-output file into `release-manifest.json`;
2. signs that manifest as `release-manifest.sigstore.json`;
3. packages the manifest, Sigstore bundle, exact policy and evidence as
   `release-evidence.tar.gz`;
4. uploads the package as a workflow artifact and attaches it to a uniquely tagged GitHub Release.

The GitHub Release avoids relying only on the 90-day workflow-artifact retention. A release can
still be deleted by an administrator; copy the three release assets to the organization's
immutable evidence archive when regulatory retention or disaster recovery requires it.

Retrieve and inspect one release with GitHub CLI:

```bash
tag=archideal-0123456789ab-run-123456789-attempt-1
release_dir="/secure/releases/$tag"
mkdir -p "$release_dir"
gh release download "$tag" \
  --repo Smartappli/ArchiDEAL \
  --pattern release-evidence.tar.gz \
  --dir "$release_dir"
tar -xzf "$release_dir/release-evidence.tar.gz" -C "$release_dir"
jq -r '.releaseId' "$release_dir/release-manifest.json"
jq -r '.images[] | "\(.valuesKey): \(.reference)"' \
  "$release_dir/release-manifest.json"
```

Copy `releaseId` into `RELEASE_ID` and those ten exact references into the production values file.
Do not substitute another release ID or digest, even from the same tag. Both are authenticated by
the same Sigstore-signed manifest.

## Promotion verification

`verify-release.py` runs before render or any `kubectl` call. It fails closed unless all of the
following are true:

- the manifest bundle has the exact trust-root identity and issuer;
- the local Git worktree is clean and its commit, repository workflow, policy hash and set of ten
  images match;
- the values-file `RELEASE_ID` is the exact lowercase DNS-label `releaseId` in the signed manifest;
- every values-file image exactly equals its signed manifest reference and allowlisted repository;
- each evidence file is a regular, non-symlink file with the signed SHA-256, and each retained
  signature/attestation archive has the expected Sigstore bundle structure;
- SBOMs are CycloneDX JSON and HIGH/CRITICAL Trivy SARIF results are empty;
- first-party provenance describes the exact repository, commit, workflow, build context and run;
- Cosign verifies the signature and both attestations for each of the ten image digests
- the registry proofs bind the official APISIX and OAuth2 Proxy base tags to their build digests
- the OAuth2 Proxy provenance matches the pinned Git commit, source archive checksum and Go builder
- the non-root runtime records identify the final digests and versions of both images, including the
  Go version and Kubernetes security options for OAuth2 Proxy.

Cosign, transparency services and registry access are mandatory for promotion. There is
deliberately no skip flag. Offline CI and change review remain supported through `render.py`; an
offline render or archived bundle inspection is not a promotion.

Run the gate independently:

```bash
make production-verify \
  PRODUCTION_VALUES=/secure/config/archideal-production-values.yaml \
  PRODUCTION_RELEASE_MANIFEST="$release_dir/release-manifest.json" \
  PRODUCTION_RELEASE_BUNDLE="$release_dir/release-manifest.sigstore.json" \
  PRODUCTION_RELEASE_EVIDENCE_DIR="$release_dir"
```
