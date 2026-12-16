# Práctica 3 · Recuperar una versión

[ArchiDEAL](README.md) · [Français](../fr/32-storage.md) · [English](../en/32-storage.md) · [Deutsch](../de/32-storage.md) · [Nederlands](../nl/32-storage.md) · **Español** · [Português](../pt/32-storage.md)

[Laboratorio interactivo](../index.html#es/32-storage)

Una clave de `media-derived` recibió objetos de 120, 84 y 96 bytes. Llamamos V1, V2 y V3 a las versiones.

## 1. Experimento

Indica los bytes devueltos en cada lectura tras las tres escrituras.

```mermaid
flowchart LR
  K["Misma clave S3"] --> V1["V1 · 120 B"]
  V1 --> V2["V2 · 84 B"] --> V3["V3 · 96 B"]
  V3 --> L["Versión actual"]
```

| Caso | Lectura S3 |
| --- | --- |
| A | `GET` |
| B | `GET versionId=V1` |
| C | `GET versionId=V2` |

Abre la práctica 3 en el laboratorio sin conexión. Predice cada resultado antes de comprobarlo y anota la regla aplicada.

## 2. Solución razonada

**A → 96 · B → 120 · C → 84**

Sin identificador se lee V3. V1 y V2 siguen accesibles por identificador. Comprueba también el hash.

## 3. Ampliación

Recupera V1 con otra clave para conservar V3. Guarda una copia independiente fuera del host.

[Recuperar una versión anterior de un objeto](13-rustfs.md)

---

← [Práctica 2 · Diagnosticar un conflicto](31-revisions.md) · [ArchiDEAL](README.md) · [Práctica 4 · Calcular un presupuesto de errores](33-budget.md) →
