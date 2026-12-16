# Práctica 6 · Elegir un punto de recuperación

[ArchiDEAL](README.md) · [Français](../fr/35-release.md) · [English](../en/35-release.md) · [Deutsch](../de/35-release.md) · [Nederlands](../nl/35-release.md) · **Español** · [Português](../pt/35-release.md)

[Laboratorio interactivo](../index.html#es/35-release)

Hay un fallo a las 10:00 UTC. En cada caso las últimas copias verificadas de PostgreSQL, Kafka y etcd comparten la hora indicada.

## 1. Experimento

¿Cuántos servicios cumplen su RPO? PostgreSQL y Kafka admiten 5 minutos y etcd 60.

```mermaid
flowchart LR
  C["Copia verificada"] --> G
  G["Intervalo a comparar con el RPO"] --> F["10:00 UTC"]
```

| Caso | Última copia UTC |
| --- | --- |
| A | `09:56` |
| B | `09:42` |
| C | `08:59` |

Abre la práctica 6 en el laboratorio sin conexión. Predice cada resultado antes de comprobarlo y anota la regla aplicada.

## 2. Solución razonada

**A → 3 · B → 1 · C → 0**

Las diferencias son 4, 18 y 61 minutos. En B solo etcd cumple su RPO. En C comunica los tres incumplimientos.

## 3. Ampliación

Explica por qué hay que restaurar y verificar incluso una copia reciente antes de reabrir las escrituras.

[Copia y recuperación](41-recovery.md)

---

← [Práctica 5 · Medir la frescura de datos](34-lag.md) · [ArchiDEAL](README.md) · [Parámetros, versiones y comandos](40-config.md) →
