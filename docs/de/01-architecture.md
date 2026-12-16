# Welchen Weg nimmt ein Temperaturmesswert?

[IoARR](README.md) · [Français](../fr/01-architecture.md) · [English](../en/01-architecture.md) · **Deutsch** · [Nederlands](../nl/01-architecture.md) · [Español](../es/01-architecture.md) · [Português](../pt/01-architecture.md)

Neben B17 steht auf dem Bildschirm 21,5 °C. Woher kommt dieser Wert? Folgen Sie im Diagramm der Messung, die der Sensor um 9 Uhr gesendet hat. Beginnen Sie dann beim Browser. Beide Wege führen zur selben Datenbank.

```mermaid
flowchart LR
  D["Sensor B17"] --> M[VerneMQ]
  M --> B["IoARRIoT-Brücke"]
  B --> K["Kafka · raw.sensor"]
  K --> C["Sensor-Konsument"]
  C --> P[(PostgreSQL 19)]
  U["Browser"] --> A[APISIX]
  A --> I[IoARRInterface]
  A --> H[IoARRHost]
  A --> R["IoARRIoT-Register"]
  A --> S[IoARRData Sensor]
  S --> P
```

## Wer ist wofür zuständig?

| Komponente | Aufgabe | Prüfpunkt |
| --- | --- | --- |
| IoARRIoT | Geräteidentität und Weiterleitung von MQTT zu Kafka | `/ioarriot/api/devices` |
| IoARRData | Dienste Core, GPS und Sensor mit getrennten Datenspeichern | `/ioarrdata/sensor/health/ready/` |
| IoARRHost | Modulkatalog, Versionen, Zustand und Routenverwaltung | `/ioarrhost/api/gateway/health/ready/` |
| IoARRInterface | React-Anwendung unter demselben Ursprung wie die APIs | `/` |

## Umgebung wählen

- **A · `compose.yaml`** — Alle vier Komponenten lokal verbinden. Nur APISIX veröffentlicht einen Port. Nutzen Sie A für das Register und die GPS-Speicherung.
- **B · `components/IoARRIoT`** — Flink, RustFS, Apicurio und Kafka mit mehreren Brokern testen. B hat eine eigene `.env` und eigene Volumes. Beenden Sie A vor dem Start von B.
- **C · `deploy/kubernetes`** — Eine private Plattform für das Betriebsteam einer Organisation vorbereiten. Datendienste sind extern. Die Schulung endet bei der lokalen Manifestgenerierung.

[Erster lokaler Start](10-start.md) · [Einen Flink-Job bis zum Speicher verfolgen](14-stream.md) · [Kubernetes ohne Bereitstellung prüfen](15-render.md)

---

← [IoARR](README.md) · [Identität, Prüfung und Speicherung](02-contracts.md) →
