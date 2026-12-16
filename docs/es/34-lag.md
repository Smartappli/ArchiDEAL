# Práctica 5 · Medir la frescura de datos

[ArchiDEAL](README.md) · [Français](../fr/34-lag.md) · [English](../en/34-lag.md) · [Deutsch](../de/34-lag.md) · [Nederlands](../nl/34-lag.md) · **Español** · [Português](../pt/34-lag.md)

[Laboratorio interactivo](../index.html#es/34-lag)

Los relojes están sincronizados en UTC. Las mediciones son del mismo día.

## 1. Experimento

Calcula la antigüedad en segundos al insertar por primera vez.

```mermaid
sequenceDiagram
    participant S as Estación
    participant K as Kafka
    participant D as DEALData
    S->>K: Hora de medición
    K->>D: raw.sensor
    D->>D: Hora de primera inserción
```

| Caso | Medición / inserción |
| --- | --- |
| A | `10:00:02 / 10:00:17` |
| B | `10:00:50 / 10:02:05` |
| C | `10:01:13 / 10:02:13` |

Abre la práctica 5 en el laboratorio sin conexión. Predice cada resultado antes de comprobarlo y anota la regla aplicada.

## 2. Solución razonada

**A → 15 · B → 75 · C → 60**

B cambia de minuto. C tarda exactamente 60 segundos. El objetivo p95 es inferior a 60 segundos. Tres muestras no representan 30 días.

## 3. Ampliación

Si el valor es negativo, revisa la hora de origen y el desfase del reloj antes de investigar Kafka.

[Supervisar del navegador a PostgreSQL](04-operations.md)

---

← [Práctica 4 · Calcular un presupuesto de errores](33-budget.md) · [ArchiDEAL](README.md) · [Práctica 6 · Elegir un punto de recuperación](35-release.md) →
