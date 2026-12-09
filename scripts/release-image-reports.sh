#!/usr/bin/env bash
set -euo pipefail

component=${1:?expected an image component}
report="trivy-${component}.json"
# Both reports describe the same digest, package inventory and vulnerability database.
trivy convert --format sarif --output "trivy-all-${component}.sarif" "$report"
trivy convert --format sarif --severity HIGH,CRITICAL --exit-code 1 \
  --output "trivy-${component}.sarif" "$report"
