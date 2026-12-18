# Pinned Alpine base: no HIGH/CRITICAL OS findings at build time.
FROM python:3.14-alpine@sha256:9d944bbbe74e157fd2489f44c5217fdf29c5edde90a11f1a99626570ae0ce193

ARG APP_HOME=/app
WORKDIR ${APP_HOME}

# Do not create .pyc files, unbuffered logs
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Copy and install Python dependencies
COPY ./sensor_layer/requirements.lock ./
RUN apk add --no-cache lz4-libs \
    && apk add --no-cache --virtual .lz4-build-deps build-base linux-headers lz4-dev \
    && pip install --no-cache-dir --require-hashes --only-binary :all: --no-binary lz4 -r requirements.lock \
    && apk del .lz4-build-deps

# Package installation is complete. Omit pip and its bundled dependencies at runtime.
RUN python -m pip uninstall --yes pip \
    && rm -rf /usr/local/lib/python3.14/ensurepip

# Copy only application files needed at runtime.
COPY ./ioarrdata_common/*.py ./ioarrdata_common/
COPY ./sensor_layer/manage.py ./manage.py
COPY ./sensor_layer/sensor/*.py ./sensor/
COPY ./sensor_layer/sensor_data/*.py ./sensor_data/
COPY ./sensor_layer/sensor_data/management/*.py ./sensor_data/management/
COPY ./sensor_layer/sensor_data/management/commands/*.py ./sensor_data/management/commands/
COPY ./sensor_layer/sensor_data/migrations/*.py ./sensor_data/migrations/
COPY ./sensor_layer/entrypoint.sh /entrypoint.sh

# User non-root
RUN chmod +x /entrypoint.sh \
    && addgroup -S -g 10001 appuser \
    && adduser -S -D -H -u 10001 -G appuser appuser \
    && chown -R appuser:appuser /app /entrypoint.sh
USER 10001:10001

# Expose the port
EXPOSE 7002

ENTRYPOINT ["/entrypoint.sh"]

# Startup command: Django ASGI via granian
CMD ["granian", "sensor.asgi:application", "--interface", "asgi", "--host", "0.0.0.0", "--port", "7002", "--workers", "4"]
