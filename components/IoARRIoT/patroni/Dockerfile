# syntax=docker/dockerfile:1.7
FROM postgis/postgis:19-3.7@sha256:1052936115a52e738342c49d26b1e3904394ff823754bc984b927aead0fb2e9f AS postgres

FROM postgres AS timescaledb
RUN apt-get update && apt-get install -y --no-install-recommends \
      build-essential cmake libssl-dev postgresql-server-dev-19 \
 && rm -rf /var/lib/apt/lists/*

# Temporary main snapshot until TimescaleDB publishes a PostgreSQL 19 release.
ADD --checksum=sha256:150333dbc23c25aeddec8a9491f70ca63ad59c3d134c550344f87b135be14242 \
    https://codeload.github.com/timescale/timescaledb/tar.gz/dc8715d7935b10f9dd552bc48757a0d93b2113e6 /tmp/timescaledb.tar.gz
WORKDIR /src
RUN tar -xzf /tmp/timescaledb.tar.gz --strip-components=1 \
 && cmake -S . -B build -DCMAKE_BUILD_TYPE=Release \
      -DPG_CONFIG=/usr/lib/postgresql/19/bin/pg_config -DREGRESS_CHECKS=OFF \
 && cmake --build build --parallel 4 \
 && DESTDIR=/output cmake --install build

FROM postgres
RUN apt-get update && apt-get install -y --no-install-recommends python3-venv \
 && rm -rf /var/lib/apt/lists/* \
 && python3 -m venv /opt/patroni \
 && /opt/patroni/bin/pip install --no-cache-dir 'patroni[etcd3]==4.1.6' 'psycopg[binary]==3.3.10' \
 && install -d -o postgres -g postgres -m 0700 /home/postgres
COPY --from=timescaledb /output/ /
ENV PATH="/opt/patroni/bin:${PATH}"
USER postgres
WORKDIR /home/postgres
ENTRYPOINT ["/bin/sh", "/scripts/start-patroni.sh"]
