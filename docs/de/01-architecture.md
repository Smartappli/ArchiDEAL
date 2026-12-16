# Welchen Weg nimmt ein Temperaturmesswert?

[ArchiDEAL](README.md) · [Français](../fr/01-architecture.md) · [English](../en/01-architecture.md) · **Deutsch** · [Nederlands](../nl/01-architecture.md) · [Español](../es/01-architecture.md) · [Português](../pt/01-architecture.md)

Um 09:00 Uhr misst Station B17 21,5 °C. Beim Abruf treffen zwei Wege aufeinander. Verfolgen Sie zuerst die Nachricht und dann die Browseranfrage.

```mermaid
flowchart LR
  D["Sensor B17"] --> M[VerneMQ]
  M --> B["DEALIoT-Brücke"]
  B --> K["Kafka · raw.sensor"]
  K --> C["Sensor-Konsument"]
  C --> P[(PostgreSQL 19)]
  U["Browser"] --> A[APISIX]
  A --> I[DEALInterface]
  A --> H[DEALHost]
  A --> R["DEALIoT-Register"]
  A --> S[DEALData Sensor]
  S --> P
```

## Wer ist wofür zuständig?

| Komponente | Aufgabe | Prüfpunkt |
| --- | --- | --- |
| DEALIoT | Geräteidentität und Weiterleitung von MQTT zu Kafka | `/dealiot/api/devices` |
| DEALData | Dienste Core, GPS und Sensor mit getrennten Datenspeichern | `/dealdata/sensor/health/ready/` |
| DEALHost | Modulkatalog, Versionen, Zustand und Routenverwaltung | `/dealhost/api/gateway/health/ready/` |
| DEALInterface | React-Anwendung unter demselben Ursprung wie die APIs | `/` |

## Umgebung wählen

- **A · `compose.yaml`** — Alle vier Komponenten lokal verbinden. Nur APISIX veröffentlicht einen Port. Nutzen Sie A für das Register und die GPS-Speicherung.
- **B · `components/DEALIoT`** — Flink, RustFS, Apicurio und Kafka mit mehreren Brokern testen. B hat eine eigene `.env` und eigene Volumes. Beenden Sie A vor dem Start von B.
- **C · `deploy/kubernetes`** — Eine private Plattform für das Betriebsteam einer Organisation vorbereiten. Datendienste sind extern. Die Schulung endet bei der lokalen Manifestgenerierung.

[Erster lokaler Start](10-start.md) · [Einen Flink-Job bis zum Speicher verfolgen](14-stream.md) · [Kubernetes ohne Bereitstellung prüfen](15-render.md)

---

← [ArchiDEAL](README.md) · [ArchiDEAL](README.md) · [Identität, Prüfung und Speicherung](02-contracts.md) →
