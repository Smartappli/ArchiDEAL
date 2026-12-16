# ¿Qué recorrido sigue una lectura de temperatura?

[IoARR](README.md) · [Français](../fr/01-architecture.md) · [English](../en/01-architecture.md) · [Deutsch](../de/01-architecture.md) · [Nederlands](../nl/01-architecture.md) · **Español** · [Português](../pt/01-architecture.md)

En la pantalla aparece 21,5 °C junto a B17. ¿De dónde sale ese valor? Sigue en el diagrama la medición que el sensor envió a las 9. Luego empieza por el navegador. Los dos recorridos llevan a la misma base de datos.

```mermaid
flowchart LR
  D["Sensor B17"] --> M[VerneMQ]
  M --> B["Puente IoARRIoT"]
  B --> K["Kafka · raw.sensor"]
  K --> C["Consumidor Sensor"]
  C --> P[(PostgreSQL 19)]
  U["Navegador"] --> A[APISIX]
  A --> I[IoARRInterface]
  A --> H[IoARRHost]
  A --> R["Registro IoARRIoT"]
  A --> S[IoARRData Sensor]
  S --> P
```

## ¿Quién hace qué?

| Componente | Responsabilidad | Punto de observación |
| --- | --- | --- |
| IoARRIoT | Identidad de dispositivos y envío de MQTT a Kafka | `/ioarriot/api/devices` |
| IoARRData | Servicios Core, GPS y Sensor con almacenes independientes | `/ioarrdata/sensor/health/ready/` |
| IoARRHost | Catálogo de módulos, versiones, estado y publicación de rutas | `/ioarrhost/api/gateway/health/ready/` |
| IoARRInterface | Interfaz React con el mismo origen que las API | `/` |

## Elige un entorno

- **A · `compose.yaml`** — Integra los cuatro componentes en un equipo. Solo APISIX publica un puerto. Usa A para el registro y la persistencia GPS.
- **B · `components/IoARRIoT`** — Prueba Flink, RustFS, Apicurio y Kafka con varios brókeres. B tiene su propio `.env` y sus volúmenes. Detén A antes de iniciar B.
- **C · `deploy/kubernetes`** — Prepara una plataforma privada para los operadores de una sola organización. Los servicios de datos son externos. La formación termina al generar los manifiestos locales.

[Primera sesión local](10-start.md) · [Seguir un trabajo de Flink hasta el almacenamiento](14-stream.md) · [Inspeccionar Kubernetes sin desplegar](15-render.md)

---

← [IoARR](README.md) · [Identidad, validación y persistencia](02-contracts.md) →
