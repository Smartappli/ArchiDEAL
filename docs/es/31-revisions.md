# Práctica 2 · Diagnosticar un conflicto

[IoARR](README.md) · [Français](../fr/31-revisions.md) · [English](../en/31-revisions.md) · [Deutsch](../de/31-revisions.md) · [Nederlands](../nl/31-revisions.md) · **Español** · [Português](../pt/31-revisions.md)

[Laboratorio interactivo](../index.html#es/31-revisions)

Has editado las fichas de tres dispositivos. Tienes permisos para modificarlas y cada solicitud PATCH es válida. ¿Alguien ha guardado un cambio mientras editabas las fichas?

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

Fíjate en C. ¿Sería seguro aceptar una revisión que el servidor aún no ha creado?

## 2. Solución razonada

**A → 200 · B → 412 · C → 412**

En A envías 1 y la ficha sigue en la revisión 1. El servidor guarda el cambio y responde con 200. En B y C la revisión actual es la 2. Tanto si envías 1 como si envías 3, recibes un 412 y la ficha queda intacta.

## 3. Ampliación

Redacta un aviso. Propón recargar la ficha antes de combinar los cambios.

[Registrar un dispositivo sin perder cambios](11-registry.md)

---

← [Práctica 1 · ¿Cuántas mediciones?](30-replay.md) · [IoARR](README.md) · [Práctica 3 · Recuperar una versión](32-storage.md) →
