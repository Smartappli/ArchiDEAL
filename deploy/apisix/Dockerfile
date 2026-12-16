FROM python:3.14-alpine@sha256:d7ffdb684990c390c2d3c08cbafabc1083317c7ceb441fb85766e511a0825e72

# Package installation is complete. Omit pip and its bundled dependencies at runtime.
RUN python -m pip uninstall --yes pip \
    && rm -rf /usr/local/lib/python3.14/ensurepip

RUN addgroup -S -g 10001 archideal \
    && adduser -S -D -H -u 10001 -G archideal archideal

WORKDIR /bootstrap
COPY --chown=10001:10001 --chmod=0555 \
    bootstrap.py health.py private_network_preflight.py /bootstrap/

USER 10001:10001

ENTRYPOINT ["python", "/bootstrap/bootstrap.py"]
