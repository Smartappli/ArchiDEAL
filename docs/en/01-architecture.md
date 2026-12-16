# Where does a temperature reading go?

[IoARR](README.md) · [Français](../fr/01-architecture.md) · **English** · [Deutsch](../de/01-architecture.md) · [Nederlands](../nl/01-architecture.md) · [Español](../es/01-architecture.md) · [Português](../pt/01-architecture.md)

At 09:00 station B17 reads 21.5 °C. Two paths meet when someone looks up the reading. Follow the message first, then the browser request.

```mermaid
flowchart LR
  D["Sensor B17"] --> M[VerneMQ]
  M --> B["IoARRIoT bridge"]
  B --> K["Kafka · raw.sensor"]
  K --> C["Sensor consumer"]
  C --> P[(PostgreSQL 19)]
  U["Browser"] --> A[APISIX]
  A --> I[IoARRInterface]
  A --> H[IoARRHost]
  A --> R["IoARRIoT registry"]
  A --> S[IoARRData Sensor]
  S --> P
```

## Who does what?

| Component | Responsibility | Where to look |
| --- | --- | --- |
| IoARRIoT | Device identity and forwarding from MQTT to Kafka | `/ioarriot/api/devices` |
| IoARRData | Core, GPS and Sensor services with separate data stores | `/ioarrdata/sensor/health/ready/` |
| IoARRHost | Module catalogue, versions, status and route publication | `/ioarrhost/api/gateway/health/ready/` |
| IoARRInterface | React application served from the same origin as the APIs | `/` |

## Choose an environment

- **A · `compose.yaml`** — Integrate all four components on a workstation. Only APISIX publishes a port. Use A for the registry and GPS persistence.
- **B · `components/IoARRIoT`** — Test Flink, RustFS, Apicurio and multi-broker Kafka. B has its own `.env` and volumes. Stop A before running B.
- **C · `deploy/kubernetes`** — Prepare a private platform for operators of a single organisation. Data services are external. Training ends at local rendering.

[First local session](10-start.md) · [Trace a Flink job to storage](14-stream.md) · [Inspect Kubernetes without deploying](15-render.md)

---

← [IoARR](README.md) · [IoARR](README.md) · [Identity, validation and storage](02-contracts.md) →
