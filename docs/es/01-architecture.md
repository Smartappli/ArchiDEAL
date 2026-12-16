# ¿Qué recorrido sigue una lectura de temperatura?

[ArchiDEAL](README.md) · [Français](../fr/01-architecture.md) · [English](../en/01-architecture.md) · [Deutsch](../de/01-architecture.md) · [Nederlands](../nl/01-architecture.md) · **Español** · [Português](../pt/01-architecture.md)

A las 09:00 la estación B17 mide 21,5 °C. Al consultar la medición se cruzan dos recorridos. Sigue primero el mensaje y después la petición del navegador.

```mermaid
flowchart LR
  D["Sensor B17"] --> M[VerneMQ]
  M --> B["Puente DEALIoT"]
  B --> K["Kafka · raw.sensor"]
  K --> C["Consumidor Sensor"]
  C --> P[(PostgreSQL 19)]
  U["Navegador"] --> A[APISIX]
  A --> I[DEALInterface]
  A --> H[DEALHost]
  A --> R["Registro DEALIoT"]
  A --> S[DEALData Sensor]
  S --> P
```

## ¿Quién hace qué?

| Componente | Responsabilidad | Punto de observación |
| --- | --- | --- |
| DEALIoT | Identidad de dispositivos y envío de MQTT a Kafka | `/dealiot/api/devices` |
| DEALData | Servicios Core, GPS y Sensor con almacenes independientes | `/dealdata/sensor/health/ready/` |
| DEALHost | Catálogo de módulos, versiones, estado y publicación de rutas | `/dealhost/api/gateway/health/ready/` |
| DEALInterface | Interfaz React con el mismo origen que las API | `/` |

## Elige un entorno

- **A · `compose.yaml`** — Integra los cuatro componentes en un equipo. Solo APISIX publica un puerto. Usa A para el registro y la persistencia GPS.
- **B · `components/DEALIoT`** — Prueba Flink, RustFS, Apicurio y Kafka con varios brókeres. B tiene su propio `.env` y sus volúmenes. Detén A antes de iniciar B.
- **C · `deploy/kubernetes`** — Prepara una plataforma privada para los operadores de una sola organización. Los servicios de datos son externos. La formación termina al generar los manifiestos locales.

[Primera sesión local](10-start.md) · [Seguir un trabajo de Flink hasta el almacenamiento](14-stream.md) · [Inspeccionar Kubernetes sin desplegar](15-render.md)

---

← [ArchiDEAL](README.md) · [ArchiDEAL](README.md) · [Identidad, validación y persistencia](02-contracts.md) →
