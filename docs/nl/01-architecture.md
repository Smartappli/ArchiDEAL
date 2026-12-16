# Welke weg legt een temperatuurmeting af?

[ArchiDEAL](README.md) · [Français](../fr/01-architecture.md) · [English](../en/01-architecture.md) · [Deutsch](../de/01-architecture.md) · **Nederlands** · [Español](../es/01-architecture.md) · [Português](../pt/01-architecture.md)

Om 09.00 uur meet station B17 21,5 °C. Wanneer iemand die meting opvraagt, komen twee routes samen. Volg eerst het bericht en daarna het browserverzoek.

```mermaid
flowchart LR
  D["Sensor B17"] --> M[VerneMQ]
  M --> B["DEALIoT-brug"]
  B --> K["Kafka · raw.sensor"]
  K --> C["Sensor-consumer"]
  C --> P[(PostgreSQL 19)]
  U["Browser"] --> A[APISIX]
  A --> I[DEALInterface]
  A --> H[DEALHost]
  A --> R["DEALIoT-register"]
  A --> S[DEALData Sensor]
  S --> P
```

## Wie doet wat?

| Onderdeel | Taak | Controlepunt |
| --- | --- | --- |
| DEALIoT | Apparaatidentiteit en overdracht van MQTT naar Kafka | `/dealiot/api/devices` |
| DEALData | Core-, GPS- en Sensor-diensten met aparte gegevensopslag | `/dealdata/sensor/health/ready/` |
| DEALHost | Modulecatalogus, versies, status en publicatie van routes | `/dealhost/api/gateway/health/ready/` |
| DEALInterface | React-interface op dezelfde oorsprong als de API’s | `/` |

## Kies een omgeving

- **A · `compose.yaml`** — Koppel alle vier de onderdelen lokaal. Alleen APISIX publiceert een poort. Gebruik A voor het register en de opslag van gps-metingen.
- **B · `components/DEALIoT`** — Test Flink, RustFS, Apicurio en Kafka met meerdere brokers. B heeft een eigen `.env` en volumes. Stop A voordat u B start.
- **C · `deploy/kubernetes`** — Bereid een privéplatform voor de beheerders van één organisatie voor. Gegevensdiensten zijn extern. De opleiding eindigt bij de lokale generatie van manifesten.

[Eerste lokale sessie](10-start.md) · [Volg een Flink-taak tot de opslag](14-stream.md) · [Kubernetes onderzoeken zonder uitrol](15-render.md)

---

← [ArchiDEAL](README.md) · [ArchiDEAL](README.md) · [Identiteit, validatie en opslag](02-contracts.md) →
