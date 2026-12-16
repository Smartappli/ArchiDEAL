# Práctica 1 · ¿Cuántas mediciones?

[IoARR](README.md) · [Français](../fr/30-replay.md) · [English](../en/30-replay.md) · [Deutsch](../de/30-replay.md) · [Nederlands](../nl/30-replay.md) · **Español** · [Português](../pt/30-replay.md)

[Laboratorio interactivo](../index.html#es/30-replay)

B17 pierde la conexión y vuelve a enviar algunas mediciones. Cada letra representa un evento completo. Dos X contienen exactamente los mismos datos. Y y Z corresponden a otras dos mediciones.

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

En cada fila, tacha las repeticiones de cada letra.

## 2. Solución razonada

**A → 1 · B → 2 · C → 3**

En A, X se guarda una sola vez. En B recibes X, luego Y y de nuevo X. Quedan dos filas. Los cinco mensajes de C contienen tres mediciones distintas, Y, X y Z.

## 3. Ampliación

Reenvía el evento GPS sin reconstruirlo. Explica por qué cambiar solo la hora altera el reenvío.

[Publicar una posición y una temperatura](12-events.md)

---

← [Taller · Decidir cuándo reanudar el servicio](22-recovery.md) · [IoARR](README.md) · [Práctica 2 · Diagnosticar un conflicto](31-revisions.md) →
