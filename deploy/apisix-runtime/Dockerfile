FROM apache/apisix:3.21.0-ubuntu@sha256:398ded33cde36b60ca7f5dd58e8d8132b41afffaf7ac4bb72db8491fc316fe55 AS upstream
USER root
# The stock entrypoint writes the standalone config when no config is mounted.
RUN rm -f /usr/local/apisix/conf/config.yaml \
          /usr/local/apisix/conf/cert/ssl_PLACE_HOLDER.crt \
          /usr/local/apisix/conf/cert/ssl_PLACE_HOLDER.key \
          /usr/local/openresty/pod/lua-resty-rsa-*/*.pod

# Build APISIX's SAML module against the runtime XML libraries.
FROM cgr.dev/chainguard/wolfi-base@sha256:cfff18f50a493b2187d38f35387a4ba2c906ecbc9fc80c3434fdb526837ed063 AS saml
RUN apk add --no-cache build-base pkgconf xmlsec-dev xmlsec-openssl
COPY --from=upstream /usr/local/openresty/luajit/include/ /include/
ADD --checksum=sha256:cee5cf492c3656c4f648076c62419e873b7c416ce2c1d51b3eda7226571fcff4 https://codeload.github.com/api7/lua-resty-saml/tar.gz/refs/tags/v0.2.7 /tmp/saml.tar.gz
WORKDIR /src
# xmlsec 1.3 uses KeyLoadEx with an explicit key type.
RUN tar xzf /tmp/saml.tar.gz --strip-components=1 \
 && sed -i 's/xmlSecCryptoAppKeyLoad(key_file, format/xmlSecCryptoAppKeyLoadEx(key_file, xmlSecKeyDataTypeUnknown, format/' src/lua_saml.c \
 && cc -shared -fPIC -O2 -fcommon -I/include/luajit-2.1 -Isrc \
      $(pkg-config --cflags xmlsec1-openssl) src/lua_saml.c src/saml.c \
      -o /saml.so $(pkg-config --libs xmlsec1-openssl)

FROM cgr.dev/chainguard/wolfi-base@sha256:cfff18f50a493b2187d38f35387a4ba2c906ecbc9fc80c3434fdb526837ed063

# Keep the APISIX distribution intact and install its OS dependencies from Wolfi.
RUN apk upgrade --no-cache \
 && apk add --no-cache bash libstdc++ libpcre2-8-0 xmlsec-openssl yaml openssl \
 && addgroup -g 636 apisix \
 && adduser -D -H -u 636 -G apisix apisix

COPY --from=upstream /usr/local/openresty/ /usr/local/openresty/
COPY --from=upstream /usr/local/brotli/ /usr/local/brotli/
COPY --from=upstream --chown=636:636 /usr/local/apisix/ /usr/local/apisix/
COPY --from=saml /saml.so /usr/local/apisix/deps/lib/lua/5.1/saml.so
COPY --from=upstream /usr/bin/apisix /usr/bin/apisix
COPY --from=upstream /docker-entrypoint.sh /docker-entrypoint.sh
COPY --chmod=755 entrypoint.sh /usr/local/bin/archideal-apisix-entrypoint
ENV PATH="/usr/local/openresty/luajit/bin:/usr/local/openresty/nginx/sbin:/usr/local/openresty/bin:${PATH}"
WORKDIR /usr/local/apisix
USER 636:636
RUN apisix version && openssl version \
 && luajit -e 'assert(package.loadlib("/usr/local/apisix/deps/lib/lua/5.1/saml.so", "luaopen_saml"))'
EXPOSE 9080 9443
STOPSIGNAL SIGQUIT
ENTRYPOINT ["/usr/local/bin/archideal-apisix-entrypoint"]
CMD ["docker-start"]
