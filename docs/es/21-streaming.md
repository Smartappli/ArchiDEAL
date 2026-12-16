# Taller · Investigar una cámara sin datos

[IoARR](README.md) · [Français](../fr/21-streaming.md) · [English](../en/21-streaming.md) · [Deutsch](../de/21-streaming.md) · [Nederlands](../nl/21-streaming.md) · **Español** · [Português](../pt/21-streaming.md)

**B · 60 min** — Siguen llegando las temperaturas de B17, pero falta el último vídeo. Una compañera sospecha que falla RustFS. ¿Podéis saber por el mensaje de la cámara si la grabación llegó al almacenamiento?

## Preparación · 10 min

Repartid ingesta, procesamiento y almacenamiento. Preparad B antes y dibujad ambas rutas.

## Experimento · 25 min

[Recuperar una versión anterior de un objeto](13-rustfs.md) · [Seguir un trabajo de Flink hasta el almacenamiento](14-stream.md) · [Práctica 3 · Recuperar una versión](32-storage.md) · [Práctica 5 · Medir la frescura de datos](34-lag.md)

Ejecutad Flink. Anotad los campos ausentes en `dlq.events`, el `source_event_id` del sensor y la ruta del último checkpoint. Revisad las cuatro series `UP`.

## Revisión entre pares · 15 min

Al mensaje rechazado le faltan `bucket`, `format` y `object_key`. Pedid al equipo emisor que complete los campos y al de almacenamiento que lea ese objeto concreto. ¿Qué demuestra esa lectura que un punto de control de Flink completado no garantiza?

## Entrega · 10 min

Entregad una cronología y un ejemplo de metadatos que deba corregir el productor. Conservad el rechazo y detened B.

| Criterio | Puntos |
| --- | --- |
| Resultado reproducible con versión y entorno | 4 |
| Prueba verificable sin credenciales | 3 |
| Causa explicada, límites y limpieza | 3 |

---

← [Taller · Validar una estación de campo](20-field.md) · [IoARR](README.md) · [Taller · Decidir cuándo reanudar el servicio](22-recovery.md) →
