# Práctica 3 · Recuperar una versión

[IoARR](README.md) · [Français](../fr/32-storage.md) · [English](../en/32-storage.md) · [Deutsch](../de/32-storage.md) · [Nederlands](../nl/32-storage.md) · **Español** · [Português](../pt/32-storage.md)

[Laboratorio interactivo](../index.html#es/32-storage)

Tu equipo ha guardado tres archivos con la misma clave en `media-derived`. V1 ocupa 120 bytes, V2 ocupa 84 y V3 ocupa 96. Una compañera necesita recuperar el primer archivo.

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

Señala la solicitud que usarías para recuperar el original. ¿Cambiará lo que vea la siguiente persona?

## 2. Solución razonada

**A → 96 · B → 120 · C → 84**

Un GET sin versión devuelve el último archivo, V3 de 96 bytes. Al pedir V1 recuperas los 120 bytes originales. V2 devuelve 84 bytes. Comprueba también el hash antes de entregar el archivo.

## 3. Ampliación

Recupera V1 con otra clave para conservar V3. Guarda una copia independiente fuera del host.

[Recuperar una versión anterior de un objeto](13-rustfs.md)

---

← [Práctica 2 · Diagnosticar un conflicto](31-revisions.md) · [IoARR](README.md) · [Práctica 4 · Calcular un presupuesto de errores](33-budget.md) →
