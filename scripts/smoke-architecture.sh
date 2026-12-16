#!/usr/bin/env bash
set -euo pipefail

ROOT=$(CDPATH='' cd -- "$(dirname -- "$0")/.." && pwd)
cd "$ROOT"

if [[ ! -f .env ]]; then
  echo "Run ./scripts/bootstrap-env.sh first." >&2
  exit 1
fi

set -a
# shellcheck disable=SC1091
source .env
set +a

python scripts/check-architecture.py --health-only

# Verify the patched XML parser is installed in the running NGINX image.
docker compose exec -T ioarrinterface apk --no-network info --installed 'libexpat>=2.11.0-r0'

# Check the image before its entrypoint runs, then the pair created in the running gateway.
docker compose run --rm --no-deps -T --entrypoint sh apisix -ec '
  test ! -e /usr/local/apisix/conf/cert/ssl_PLACE_HOLDER.key
  test ! -e /usr/local/apisix/conf/cert/ssl_PLACE_HOLDER.crt
  test -z "$(find /usr/local/openresty/pod -name "lua-resty-rsa*.pod" -print -quit)"
'
docker compose exec -T apisix sh -ec '
  fallback=/usr/local/apisix/conf/cert/ssl_PLACE_HOLDER
  test "$(id -u):$(id -g)" = 636:636
  test "$(stat -c %u:%a "$fallback.key")" = 636:600
  cert_pub=$(openssl x509 -in "$fallback.crt" -noout -pubkey)
  key_pub=$(openssl pkey -in "$fallback.key" -pubout)
  test "$cert_pub" = "$key_pub"
  printf "%s\n" "$cert_pub" | openssl pkey -pubin -text -noout | grep -q "ASN1 OID: secp384r1"
'

bridge_ready=false
for _attempt in {1..60}; do
  if docker compose exec -T mqtt-kafka-bridge \
    /usr/local/bin/ioarriot-mqtt-kafka-bridge --healthcheck; then
    bridge_ready=true
    break
  fi
  sleep 2
done
if [[ "$bridge_ready" != true ]]; then
  echo "MQTT-to-Kafka bridge did not become ready." >&2
  exit 1
fi

device_id="ioarr-smoke-$(date +%s)"
timestamp=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
gps_message_id="$device_id-gps"
sensor_message_id="$device_id-sensor"
gps_payload=$(printf \
  '{"message_id":"%s","timestamp":"%s","latitude":50.8503,"longitude":4.3517}' \
  "$gps_message_id" "$timestamp")
sensor_payload=$(printf \
  '{"message_id":"%s","timestamp":"%s","sensor_type":"temperature","value":21.5,"unit":"celsius"}' \
  "$sensor_message_id" "$timestamp")

python scripts/check-device-registry.py --device-id "$device_id-registry"

publish() {
  local topic=$1
  local payload=$2
  docker compose --profile tools run --rm --no-deps mqtt-client \
    -h vernemq -p 1883 -u admin -P "$VERNEMQ_ADMIN_PASSWORD" \
    -q 1 -t "$topic" -m "$payload"
}

verify_events() {
  local layer
  for layer in gps sensor; do
    docker compose exec -T "ioarrdata-$layer" python - \
      --compose-event-layer "$layer" --device-id "$device_id" < scripts/check-architecture.py
  done
}

publish "devices/$device_id/gps" "$gps_payload"
publish "devices/$device_id/sensor" "$sensor_payload"
verify_events

# A source-provided stable message_id is scoped by the bridge to this device and
# topic. Replaying the same source event must therefore remain idempotent in IoARRData.
publish "devices/$device_id/gps" "$gps_payload"
verify_events

echo "IoARR end-to-end smoke test passed for $device_id."
