# Práctica 1 · ¿Cuántas mediciones?

[ArchiDEAL](README.md) · [Français](../fr/30-replay.md) · [English](../en/30-replay.md) · [Deutsch](../de/30-replay.md) · [Nederlands](../nl/30-replay.md) · **Español** · [Português](../pt/30-replay.md)

[Laboratorio interactivo](../index.html#es/30-replay)

Un dispositivo reenvía tras perder la conexión. Cada letra representa un evento completo. Las letras iguales son idénticas y las diferentes tienen contenidos distintos.

## 1. Experimento

Calcula las filas guardadas por caso partiendo de una tabla vacía. Cuenta aparte las entregas.

```mermaid
flowchart LR
  X["Entrega"] --> K[Kafka]
  K --> D{"¿Ya guardado?"}
  D --> Y["Sí · conservar"]
  D --> N["No · insertar"]
```

| Caso | Entregas MQTT |
| --- | --- |
| A | `X X` |
| B | `X Y X` |
| C | `Y X Y Z Y` |

Abre la práctica 1 en el laboratorio sin conexión. Predice cada resultado antes de comprobarlo y anota la regla aplicada.

## 2. Solución razonada

**A → 1 · B → 2 · C → 3**

En B tres entregas contienen dos eventos. La segunda X no añade una fila. En C, Z añade una medición pese a las repeticiones de Y.

## 3. Ampliación

Reenvía el evento GPS sin reconstruirlo. Explica por qué cambiar solo la hora altera el reenvío.

[Publicar una posición y una temperatura](12-events.md)

---

← [Taller · Decidir cuándo reanudar el servicio](22-recovery.md) · [ArchiDEAL](README.md) · [Práctica 2 · Diagnosticar un conflicto](31-revisions.md) →
