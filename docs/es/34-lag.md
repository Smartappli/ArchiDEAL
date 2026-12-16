# Práctica 5 · Medir la frescura de datos

[IoARR](README.md) · [Français](../fr/34-lag.md) · [English](../en/34-lag.md) · [Deutsch](../de/34-lag.md) · [Nederlands](../nl/34-lag.md) · **Español** · [Português](../pt/34-lag.md)

[Laboratorio interactivo](../index.html#es/34-lag)

B17 midió la temperatura a las 10:00:50. PostgreSQL la guardó a las 10:02:05. ¿Cuánto tiempo pasó? Los tres casos corresponden al mismo día y los relojes están sincronizados en UTC.

## 1. Experimento

Calcula la antigüedad en segundos al insertar por primera vez.

```mermaid
sequenceDiagram
    participant S as Estación
    participant K as Kafka
    participant D as IoARRData
    S->>K: Hora de medición
    K->>D: raw.sensor
    D->>D: Hora de primera inserción
```

| Caso | Medición / inserción |
| --- | --- |
| A | `10:00:02 / 10:00:17` |
| B | `10:00:50 / 10:02:05` |
| C | `10:01:13 / 10:02:13` |

Si el contador de segundos vuelve a cero, divide el intervalo en tramos al cambiar de minuto y suma los segundos.

## 2. Solución razonada

**A → 15 · B → 75 · C → 60**

En A pasan 15 segundos. En B cuenta 10 segundos hasta el minuto siguiente, luego 60 y después 5. En total son 75 segundos. En C pasan exactamente 60. El objetivo es que el percentil 95 quede por debajo de 60 segundos. Para evaluarlo necesitas los datos de los 30 días.

## 3. Ampliación

Si el valor es negativo, revisa la hora de origen y el desfase del reloj antes de investigar Kafka.

[Supervisar del navegador a PostgreSQL](04-operations.md)

---

← [Práctica 4 · Calcular un presupuesto de errores](33-budget.md) · [IoARR](README.md) · [Práctica 6 · Elegir un punto de recuperación](35-release.md) →
