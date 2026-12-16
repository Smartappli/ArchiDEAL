# Práctica 6 · Elegir un punto de recuperación

[IoARR](README.md) · [Français](../fr/35-release.md) · [English](../en/35-release.md) · [Deutsch](../de/35-release.md) · [Nederlands](../nl/35-release.md) · **Español** · [Português](../pt/35-release.md)

[Laboratorio interactivo](../index.html#es/35-release)

El sitio deja de funcionar a las 10:00 UTC. En cada caso tienes tres copias de seguridad verificadas, una de PostgreSQL, otra de Kafka y otra de etcd. Las tres se hicieron a la hora que figura en la fila.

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

Calcula una vez por fila la diferencia en minutos. Compárala con el límite de cada servicio y cuenta cuántos lo cumplen.

## 2. Solución razonada

**A → 3 · B → 1 · C → 0**

A las 09:56 faltan 4 minutos para el fallo y los tres servicios cumplen su objetivo. A las 09:42 la diferencia es de 18 minutos. Solo etcd cumple su objetivo. A las 08:59 la diferencia llega a 61 minutos. Informa del incumplimiento de los tres servicios.

## 3. Ampliación

Explica por qué hay que restaurar y verificar incluso una copia reciente antes de reabrir las escrituras.

[Copia y recuperación](41-recovery.md)

---

← [Práctica 5 · Medir la frescura de datos](34-lag.md) · [IoARR](README.md) · [Parámetros, versiones y comandos](40-config.md) →
