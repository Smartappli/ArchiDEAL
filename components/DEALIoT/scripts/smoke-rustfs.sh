#!/usr/bin/env bash
set -euo pipefail

# Keep the test volumes and credentials separate from any local deployment.
cd "$(dirname "$0")/.."
project="rustfs-smoke-$(openssl rand -hex 8)"
RUSTFS_ACCESS_KEY="$(openssl rand -hex 16)"
RUSTFS_SECRET_KEY="$(openssl rand -hex 16)"
export RUSTFS_ACCESS_KEY RUSTFS_SECRET_KEY

compose() {
  docker compose -p "$project" --env-file .env.example -f docker-compose.yml "$@"
}

trap 'compose down --volumes' EXIT
compose up -d --wait --wait-timeout 240 rustfs
compose run --rm --no-deps -T rustfs-init
compose run --rm --no-deps -T --entrypoint /bin/sh rustfs-init -se <<'S3'
AWS_ACCESS_KEY_ID="$(cat /run/secrets/rustfs_access_key)"
AWS_SECRET_ACCESS_KEY="$(cat /run/secrets/rustfs_secret_key)"
export AWS_ACCESS_KEY_ID AWS_SECRET_ACCESS_KEY AWS_DEFAULT_REGION=us-east-1

s3api() {
  aws --endpoint-url http://rustfs:9000 s3api "$@"
}

test "$(s3api list-buckets --query 'length(Buckets)' --output text)" = 8
for bucket in flink-checkpoints flink-savepoints; do
  s3api head-bucket --bucket "$bucket" >/dev/null
done

put_version() {
  printf '%s' "$1" > /tmp/body
  s3api put-object --bucket media-derived --key test.txt --body /tmp/body --query VersionId --output text
}

first="$(put_version first)"
second="$(put_version second)"
test "$first" != "$second"
s3api get-object --bucket media-derived --key test.txt --version-id "$first" /tmp/original >/dev/null
s3api get-object --bucket media-derived --key test.txt /tmp/latest >/dev/null
test "$(cat /tmp/original)" = first
test "$(cat /tmp/latest)" = second
echo "RustFS S3 bucket and object version checks passed."
S3
