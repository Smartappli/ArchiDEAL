# Práctica 4 · Calcular un presupuesto de errores

[ArchiDEAL](README.md) · [Français](../fr/33-budget.md) · [English](../en/33-budget.md) · [Deutsch](../de/33-budget.md) · [Nederlands](../nl/33-budget.md) · **Español** · [Português](../pt/33-budget.md)

[Laboratorio interactivo](../index.html#es/33-budget)

El objetivo a 30 días es un 99,9 % de peticiones válidas sin error. Cuenta las respuestas 2xx, 3xx y 5xx.

## 1. Experimento

¿Cuántos errores adicionales admite el presupuesto? Si se agotó, introduce cero.

```mermaid
flowchart LR
  A["Peticiones válidas"] --> B["× 0.001"]
  B --> C["− 5xx"] --> R["Presupuesto restante"]
```

| Caso | Peticiones válidas / 5xx |
| --- | --- |
| A | `10000 / 4` |
| B | `100000 / 73` |
| C | `50000 / 54` |

Abre la práctica 4 en el laboratorio sin conexión. Predice cada resultado antes de comprobarlo y anota la regla aplicada.

## 2. Solución razonada

**A → 6 · B → 27 · C → 0**

Multiplica el total por 0,001 y resta los errores. En C el presupuesto de 50 se supera en 4.

## 3. Ampliación

¿Qué fallo queda oculto? Un fallo OIDC puede bloquear peticiones antes de APISIX. Añade una prueba de acceso.

[Supervisar del navegador a PostgreSQL](04-operations.md)

---

← [Práctica 3 · Recuperar una versión](32-storage.md) · [ArchiDEAL](README.md) · [Práctica 5 · Medir la frescura de datos](34-lag.md) →
