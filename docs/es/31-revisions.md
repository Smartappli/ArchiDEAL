# Práctica 2 · Diagnosticar un conflicto

[ArchiDEAL](README.md) · [Français](../fr/31-revisions.md) · [English](../en/31-revisions.md) · [Deutsch](../de/31-revisions.md) · [Nederlands](../nl/31-revisions.md) · **Español** · [Português](../pt/31-revisions.md)

[Laboratorio interactivo](../index.html#es/31-revisions)

Un operador envía un PATCH válido y autorizado. Cada fila representa un dispositivo distinto.

## 1. Experimento

Predice el código HTTP. Compara la revisión actual con el valor entre comillas de `If-Match`.

```mermaid
flowchart TD
  A[PATCH] --> D{"¿Revisión = If-Match?"}
  D --> M["Coincide · guardar"]
  D --> C["Conflicto · recargar"]
```

| Caso | Revisión / If-Match |
| --- | --- |
| A | `1 / "1"` |
| B | `2 / "1"` |
| C | `2 / "3"` |

Abre la práctica 2 en el laboratorio sin conexión. Predice cada resultado antes de comprobarlo y anota la regla aplicada.

## 2. Solución razonada

**A → 200 · B → 412 · C → 412**

Solo A coincide. B está desactualizado y C anticipa una revisión futura. El servidor exige igualdad y conserva los datos en caso de conflicto.

## 3. Ampliación

Redacta un aviso. Propón recargar la ficha antes de combinar los cambios.

[Registrar un dispositivo sin perder cambios](11-registry.md)

---

← [Práctica 1 · ¿Cuántas mediciones?](30-replay.md) · [ArchiDEAL](README.md) · [Práctica 3 · Recuperar una versión](32-storage.md) →
