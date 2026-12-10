FROM apache/apisix:3.21.0-ubuntu@sha256:398ded33cde36b60ca7f5dd58e8d8132b41afffaf7ac4bb72db8491fc316fe55
USER root
RUN apt-get update \
 && DEBIAN_FRONTEND=noninteractive apt-get upgrade -y --no-install-recommends \
 && dpkg --compare-versions "$(dpkg-query -W -f='${Version}' libc6)" ge 2.39-0ubuntu8.13 \
 && dpkg --compare-versions "$(dpkg-query -W -f='${Version}' libc-bin)" ge 2.39-0ubuntu8.13 \
 && dpkg --compare-versions "$(dpkg-query -W -f='${Version}' tar)" ge 1.35+dfsg-3ubuntu0.5 \
 && rm -rf /var/lib/apt/lists/* \
 && rm -f /usr/local/apisix/conf/cert/ssl_PLACE_HOLDER.crt \
          /usr/local/apisix/conf/cert/ssl_PLACE_HOLDER.key \
          /usr/local/openresty/pod/lua-resty-rsa-*/*.pod
COPY --chmod=755 entrypoint.sh /usr/local/bin/archideal-apisix-entrypoint
USER 636:636
ENTRYPOINT ["/usr/local/bin/archideal-apisix-entrypoint"]
CMD ["docker-start"]
