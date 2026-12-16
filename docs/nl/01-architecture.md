# Welke weg legt een temperatuurmeting af?

[IoARR](README.md) · [Français](../fr/01-architecture.md) · [English](../en/01-architecture.md) · [Deutsch](../de/01-architecture.md) · **Nederlands** · [Español](../es/01-architecture.md) · [Português](../pt/01-architecture.md)

Op het scherm staat 21,5 °C naast B17. Waar komt die waarde vandaan? Volg in het schema de meting die de sensor om 9 uur verstuurde. Begin daarna bij de browser. Beide routes komen uit bij dezelfde databank.

```mermaid
flowchart LR
  D["Sensor B17"] --> M[VerneMQ]
  M --> B["IoARRIoT-brug"]
  B --> K["Kafka · raw.sensor"]
  K --> C["Sensor-consumer"]
  C --> P[(PostgreSQL 19)]
  U["Browser"] --> A[APISIX]
  A --> I[IoARRInterface]
  A --> H[IoARRHost]
  A --> R["IoARRIoT-register"]
  A --> S[IoARRData Sensor]
  S --> P
```

## Wie doet wat?

| Onderdeel | Taak | Controlepunt |
| --- | --- | --- |
| IoARRIoT | Apparaatidentiteit en overdracht van MQTT naar Kafka | `/ioarriot/api/devices` |
| IoARRData | Core-, GPS- en Sensor-diensten met aparte gegevensopslag | `/ioarrdata/sensor/health/ready/` |
| IoARRHost | Modulecatalogus, versies, status en publicatie van routes | `/ioarrhost/api/gateway/health/ready/` |
| IoARRInterface | React-interface op dezelfde oorsprong als de API’s | `/` |

## Kies een omgeving

- **A · `compose.yaml`** — Koppel alle vier de onderdelen lokaal. Alleen APISIX publiceert een poort. Gebruik A voor het register en de opslag van gps-metingen.
- **B · `components/IoARRIoT`** — Test Flink, RustFS, Apicurio en Kafka met meerdere brokers. B heeft een eigen `.env` en volumes. Stop A voordat u B start.
- **C · `deploy/kubernetes`** — Bereid een privéplatform voor de beheerders van één organisatie voor. Gegevensdiensten zijn extern. De opleiding eindigt bij de lokale generatie van manifesten.

[Eerste lokale sessie](10-start.md) · [Volg een Flink-taak tot de opslag](14-stream.md) · [Kubernetes onderzoeken zonder uitrol](15-render.md)

---

← [IoARR](README.md) · [Identiteit, validatie en opslag](02-contracts.md) →
