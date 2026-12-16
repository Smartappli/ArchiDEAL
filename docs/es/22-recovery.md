# Taller · Decidir cuándo reanudar el servicio

[ArchiDEAL](README.md) · [Français](../fr/22-recovery.md) · [English](../en/22-recovery.md) · [Deutsch](../de/22-recovery.md) · [Nederlands](../nl/22-recovery.md) · **Español** · [Português](../pt/22-recovery.md)

**C · 60 min** — Simulación sin acceso al clúster. A las 10:00 UTC falla la región principal.

## Preparación · 10 min

Asignad responsables del incidente, de datos y de observación. Copias verificadas de PostgreSQL a las 09:57, Kafka a las 09:51 y etcd a las 09:20.

## Experimento · 25 min

[Inspeccionar Kubernetes sin desplegar](15-render.md) · [Práctica 4 · Calcular un presupuesto de errores](33-budget.md) · [Práctica 6 · Elegir un punto de recuperación](35-release.md) · [Copia y recuperación](41-recovery.md)

Calculad la pérdida potencial por servicio. Dibujad la pausa de escrituras, la recuperación aislada y la comparación de offsets con las filas guardadas.

## Revisión entre pares · 15 min

La interfaz devuelve HTTP 200. Aplazad la reanudación. Kafka lleva nueve minutos de retraso con un límite de cinco. Buscad una copia más reciente y cuantificad los eventos perdidos.

## Entrega · 10 min

Documentad hora, desviaciones, controles pendientes, responsable y próxima revisión.

| Criterio | Puntos |
| --- | --- |
| Resultado reproducible con versión y entorno | 4 |
| Prueba verificable sin credenciales | 3 |
| Causa explicada, límites y limpieza | 3 |

---

← [Taller · Investigar una cámara sin datos](21-streaming.md) · [ArchiDEAL](README.md) · [Práctica 1 · ¿Cuántas mediciones?](30-replay.md) →
