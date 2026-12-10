#!/usr/bin/env bash
set -euo pipefail

: "${1:?expected a registry command}"
for delay in 3 6 12 24 48 60; do
  if "$@"; then
    exit 0
  fi
  printf 'Registry operation failed, retrying in %s seconds.\n' "$delay" >&2
  sleep "$delay"
done
exec "$@"
