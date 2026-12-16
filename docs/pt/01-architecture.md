# Que percurso faz uma medição de temperatura?

[IoARR](README.md) · [Français](../fr/01-architecture.md) · [English](../en/01-architecture.md) · [Deutsch](../de/01-architecture.md) · [Nederlands](../nl/01-architecture.md) · [Español](../es/01-architecture.md) · **Português**

No ecrã, junto à B17, lê-se 21,5 °C. De onde vem este valor? Siga no diagrama a medição que o sensor enviou às 9 h. Depois, comece pelo navegador. Os dois percursos chegam à mesma base de dados.

```mermaid
flowchart LR
  D["Sensor B17"] --> M[VerneMQ]
  M --> B["Ponte IoARRIoT"]
  B --> K["Kafka · raw.sensor"]
  K --> C["Consumidor Sensor"]
  C --> P[(PostgreSQL 19)]
  U["Navegador"] --> A[APISIX]
  A --> I[IoARRInterface]
  A --> H[IoARRHost]
  A --> R["Registo IoARRIoT"]
  A --> S[IoARRData Sensor]
  S --> P
```

## Quem faz o quê?

| Componente | Responsabilidade | Ponto de observação |
| --- | --- | --- |
| IoARRIoT | Identidade dos dispositivos e envio de MQTT para Kafka | `/ioarriot/api/devices` |
| IoARRData | Serviços Core, GPS e Sensor com armazenamento separado | `/ioarrdata/sensor/health/ready/` |
| IoARRHost | Catálogo de módulos, versões, estado e publicação de rotas | `/ioarrhost/api/gateway/health/ready/` |
| IoARRInterface | Interface React com a mesma origem que as API | `/` |

## Escolha um ambiente

- **A · `compose.yaml`** — Integre os quatro componentes numa máquina. Só o APISIX publica uma porta. Use A para o registo e a persistência GPS.
- **B · `components/IoARRIoT`** — Teste Flink, RustFS, Apicurio e Kafka com vários brokers. B tem o seu próprio `.env` e volumes. Pare A antes de iniciar B.
- **C · `deploy/kubernetes`** — Prepare uma plataforma privada para os operadores de uma só organização. Os serviços de dados são externos. A formação termina com a geração local dos manifestos.

[Primeira sessão local](10-start.md) · [Acompanhar uma tarefa Flink até ao armazenamento](14-stream.md) · [Inspecionar o Kubernetes sem implementar](15-render.md)

---

← [IoARR](README.md) · [Identidade, validação e persistência](02-contracts.md) →
