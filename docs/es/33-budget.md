# Práctica 4 · Calcular un presupuesto de errores

[IoARR](README.md) · [Français](../fr/33-budget.md) · [English](../en/33-budget.md) · [Deutsch](../de/33-budget.md) · [Nederlands](../nl/33-budget.md) · **Español** · [Português](../pt/33-budget.md)

[Laboratorio interactivo](../index.html#es/33-budget)

Revisas 30 días de tráfico de APISIX. El objetivo es que el 99,9 % de las solicitudes contabilizadas tenga éxito. La primera cifra incluye las respuestas 2xx, 3xx y 5xx. La segunda solo cuenta los errores 5xx.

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

Calcula primero cuántos errores admite el objetivo y resta los que ya has observado.

## 2. Solución razonada

**A → 6 · B → 27 · C → 0**

Se admite un error por cada mil solicitudes. En A quedan 6 de los 10 permitidos tras registrar 4 errores. En B quedan 27 de 100 tras registrar 73. En C hay 54 errores, 4 por encima del límite de 50. El margen restante es cero.

## 3. Ampliación

¿Qué fallo queda oculto? Un fallo OIDC puede bloquear peticiones antes de APISIX. Añade una prueba de acceso.

[Supervisar del navegador a PostgreSQL](04-operations.md)

---

← [Práctica 3 · Recuperar una versión](32-storage.md) · [IoARR](README.md) · [Práctica 5 · Medir la frescura de datos](34-lag.md) →
