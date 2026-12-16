# syntax=docker/dockerfile:1.7
FROM quay.io/debezium/connect:3.6.4.Final@sha256:9ee22dadfe44fefc03dd943a626f276d7b59594b0166af9cafa8b7c352838f5a AS connect

# TimescaleDB 2.29 removed chunk.schema_name and chunk.table_name.
# Rebuild only the metadata reader until the upstream transform uses the public view.
FROM eclipse-temurin:21-jdk AS metadata
WORKDIR /build
ADD --checksum=sha256:358cb703bda00b67c5e18bf2291f28e47dd643a37cc5a61bcc6d4dce4d6d4d46 \
    https://repo.maven.apache.org/maven2/io/debezium/debezium-connector-postgres/3.6.4.Final/debezium-connector-postgres-3.6.4.Final-sources.jar sources.jar
RUN --mount=from=connect,source=/kafka,target=/kafka \
    set -eu; \
    plugin=/kafka/connect/debezium-connector-postgres; \
    src=io/debezium/connector/postgresql/transforms/timescaledb/QueryInformationSchemaMetadata.java; \
    jar xf sources.jar "$src"; \
    sed -i '/String QUERY_CHUNK_TO_HYPERTABLE =/,/CATALOG_SCHEMA);/c\    private static final String QUERY_CHUNK_TO_HYPERTABLE = "SELECT chunk_schema, chunk_name, hypertable_schema, hypertable_name FROM timescaledb_information.chunks";' "$src"; \
    grep -q 'FROM timescaledb_information.chunks' "$src"; \
    javac -proc:none -cp "$plugin/*:/kafka/libs/*" -d classes "$src"; \
    cp "$plugin/debezium-connector-postgres-3.6.4.Final.jar" connector.jar; \
    jar uf connector.jar -C classes .

FROM connect
COPY --from=metadata --chown=kafka:kafka /build/connector.jar /kafka/connect/debezium-connector-postgres/debezium-connector-postgres-3.6.4.Final.jar
