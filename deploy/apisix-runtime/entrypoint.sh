#!/bin/sh
set -eu

# APISIX loads a fallback TLS pair before selecting a configured SNI certificate.
case "${1:-}" in
    docker-start|apisix|/usr/bin/apisix)
        if [ "${2:-}" != version ]; then
            prefix=${APISIX_PREFIX:-/usr/local/apisix}
            fallback="$prefix/conf/cert/ssl_PLACE_HOLDER"
            if [ ! -s "$fallback.key" ] || [ ! -s "$fallback.crt" ]; then
                temp_dir=$(mktemp -d "$prefix/conf/cert/.tls.XXXXXXXX")
                trap 'rm -rf "$temp_dir"' EXIT
                openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 \
                    -noenc -days 365 -subj '/CN=apisix.invalid' \
                    -keyout "$temp_dir/key" -out "$temp_dir/cert"
                chmod 600 "$temp_dir/key"
                mv "$temp_dir/key" "$fallback.key"
                mv "$temp_dir/cert" "$fallback.crt"
                rmdir "$temp_dir"
                trap - EXIT
            fi
        fi
        ;;
esac
exec /docker-entrypoint.sh "$@"
