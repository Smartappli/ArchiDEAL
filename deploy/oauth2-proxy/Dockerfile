FROM golang:1.27.5-trixie@sha256:523e75d7317f946a01ec5c2be132f9b54a7440a23c82cc1c05410652921e8001 AS build
ENV GOTOOLCHAIN=local CGO_ENABLED=0
WORKDIR /src
ADD --checksum=sha256:94efdcf4199c8a7d3a9e6f7cd733dc4ac6817101a9880755bd21b87b5f1c6a0e https://codeload.github.com/oauth2-proxy/oauth2-proxy/tar.gz/ea755ac07aa200acc22e02f95d25b91de6c9fe20 /tmp/source.tar.gz
COPY go-dependencies.patch /tmp/go-dependencies.patch
RUN tar -xzf /tmp/source.tar.gz --strip-components=1 \
 && git apply /tmp/go-dependencies.patch \
 && go mod download \
 && go mod verify \
 && go build -mod=readonly -trimpath -ldflags="-X github.com/oauth2-proxy/oauth2-proxy/v7/pkg/version.VERSION=v7.15.6-archideal" -o /out/oauth2-proxy .

FROM quay.io/oauth2-proxy/oauth2-proxy:v7.15.6@sha256:c3415e8660af553f5e18f5d90db050614c02493c0ac6260ac59442f6d9b12048
COPY --from=build /out/oauth2-proxy /bin/oauth2-proxy
