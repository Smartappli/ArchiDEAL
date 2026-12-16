# IoARRData Documentation

This directory contains operator, contributor, and community documentation for IoARRData.

## Start Here

- Repository overview and local validation: `../README.md`
- Contributor rules: `../CONTRIBUTING.md`
- Support boundaries: `../SUPPORT.md`
- Security reporting: `../SECURITY.md`
- Scientific metadata, WildFi HTTP/listing and Kafka contracts: `api-contracts.md`
- Progressive refactor roadmap: `refactor-roadmap.md`
- Community guide: `community/README.md`

## Scope

IoARRData provides the Django data services behind the IoARR suite:

- `core_layer` for projects, members, observed objects, and experiments.
- `gps_layer` for GPS data and WildFi `raw.gps` persistence.
- `sensor_layer` for sensor data and WildFi `raw.sensor` persistence.
- `ioarrdata_common` for shared ingestion, model, serializer, and Kafka helpers.

Documentation should stay practical: describe reproducible setup, validation commands, data contracts, operational impact, and support boundaries.
