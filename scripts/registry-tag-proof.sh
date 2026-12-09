#!/usr/bin/env bash
set -euo pipefail
tagged_reference="${EXPECTED_REPOSITORY}:${APPROVED_TAG}"
registry_manifest="registry-manifest-${COMPONENT}.json"
docker buildx imagetools inspect "$tagged_reference" \
  --format '{{json .Manifest}}' > "$registry_manifest"
resolved_digest="$(jq -er '.digest | select(type == "string" and test("^sha256:[0-9a-f]{64}$"))' "$registry_manifest")"
expected_digest="sha256:${IMAGE##*@sha256:}"
if [[ "$resolved_digest" != "$expected_digest" ]]; then
  echo "The approved upstream tag resolves to ${resolved_digest}, not the configured ${expected_digest}." >&2
  exit 1
fi
jq -n \
  --arg component "${COMPONENT}" \
  --arg source_release "$SOURCE_RELEASE" \
  --arg source_tag "$SOURCE_TAG" \
  --arg approved_tag "$APPROVED_TAG" \
  --arg tagged_reference "$tagged_reference" \
  --arg resolved_digest "$resolved_digest" \
  --arg immutable_reference "$IMAGE" \
  --slurpfile registry_manifest "$registry_manifest" \
  '{
    schemaVersion: "archideal.registry-tag-proof/v1",
    component: $component,
    sourceRelease: $source_release,
    sourceTag: $source_tag,
    approvedImageTag: $approved_tag,
    taggedReference: $tagged_reference,
    resolvedDigest: $resolved_digest,
    immutableReference: $immutable_reference,
    registryManifest: $registry_manifest[0]
  }' > "registry-tag-proof-${COMPONENT}.json"
rm "$registry_manifest"
