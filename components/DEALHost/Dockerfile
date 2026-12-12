FROM python:3.14-alpine@sha256:fc403c2c50f4565c87acd31ec1c134cd3bbd7819a35f3018307515d7ed1f6c86

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DEALHOST_DB_PATH=/data/db.sqlite3

WORKDIR /app

RUN addgroup -S -g 10001 dealhost \
    && adduser -S -D -H -u 10001 -G dealhost dealhost

COPY requirements.lock /tmp/requirements.lock

RUN pip install --no-cache-dir --require-hashes --only-binary :all: \
        -r /tmp/requirements.lock \
    && rm /tmp/requirements.lock

# Package installation is complete. Omit pip and its bundled dependencies at runtime.
RUN python -m pip uninstall --yes pip \
    && rm -rf /usr/local/lib/python3.14/ensurepip

COPY --chown=10001:10001 . /app

RUN mkdir -p /data /app/staticfiles \
    && chown -R 10001:10001 /data /app/staticfiles

USER 10001:10001

EXPOSE 8000

ENTRYPOINT ["/app/docker-entrypoint.sh"]
CMD ["granian", "--host", "0.0.0.0", "--port", "8000", "--interface", "asgi", "dealhost.asgi:application"]
