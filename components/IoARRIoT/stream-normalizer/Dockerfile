FROM rust:1.85-bookworm AS builder

WORKDIR /src

RUN apt-get update \
    && apt-get install -y --no-install-recommends cmake pkg-config libssl-dev libsasl2-dev libcurl4-openssl-dev \
    && rm -rf /var/lib/apt/lists/*

COPY Cargo.toml Cargo.lock ./
COPY ioarriot-event-contracts/Cargo.toml ioarriot-event-contracts/Cargo.toml
COPY ioarriot-event-contracts/src ioarriot-event-contracts/src
COPY mqtt-kafka-bridge/Cargo.toml mqtt-kafka-bridge/Cargo.toml
COPY mqtt-kafka-bridge/src mqtt-kafka-bridge/src
COPY stream-normalizer/Cargo.toml stream-normalizer/Cargo.toml
COPY stream-normalizer/src stream-normalizer/src
COPY wildfi-decoder-runner/Cargo.toml wildfi-decoder-runner/Cargo.toml
COPY wildfi-decoder-runner/src wildfi-decoder-runner/src

RUN cargo build --release --locked -p ioarriot-stream-normalizer

FROM debian:bookworm-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates libsasl2-2 wget \
    && rm -rf /var/lib/apt/lists/* \
    && groupadd --system appuser \
    && useradd --system --gid appuser --home-dir /nonexistent --shell /usr/sbin/nologin appuser

COPY --from=builder --chown=root:root --chmod=0555 \
    /src/target/release/ioarriot-stream-normalizer \
    /usr/local/bin/ioarriot-stream-normalizer

USER appuser

CMD ["ioarriot-stream-normalizer"]
