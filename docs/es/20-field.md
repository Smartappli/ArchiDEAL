# Taller · Validar una estación de campo

[IoARR](README.md) · [Français](../fr/20-field.md) · [English](../en/20-field.md) · [Deutsch](../de/20-field.md) · [Nederlands](../nl/20-field.md) · **Español** · [Português](../pt/20-field.md)

**A · 60 min** — Acabáis de instalar B17 en el campo. Tras un corte de conexión, la estación vuelve a enviar su posición GPS. Antes de que el equipo de investigación use los datos, mostradle cómo comprobar si la posición se ha contado dos veces.

## Preparación · 10 min

Por parejas, iniciad A y anotad commit, puerto y hora UTC. Una persona publica y otra predice y comprueba los resultados.

## Experimento · 25 min

[Registrar un dispositivo sin perder cambios](11-registry.md) · [Publicar una posición y una temperatura](12-events.md) · [Práctica 1 · ¿Cuántas mediciones?](30-replay.md) · [Práctica 2 · Diagnosticar un conflicto](31-revisions.md)

Cread un dispositivo y simulad un conflicto. Publicad las dos mediciones con el identificador del tutorial MQTT. Anotad ambos identificadores por separado. Registro e ingesta se verifican independientemente.

## Revisión entre pares · 15 min

Intercambiad los papeles. Antes de reenviar la posición, calculad cuántas filas esperáis ver. Comparad los temas de MQTT y Kafka, las respuestas HTTP y el número de filas. Si la página de inicio devuelve un 200, ¿qué medición podéis asegurar que se ha guardado?

## Entrega · 10 min

Entregad una comparación con tres publicaciones, dos mediciones y el conflicto 412. Retirad la ficha de prueba y ejecutad `make down`.

| Criterio | Puntos |
| --- | --- |
| Resultado reproducible con versión y entorno | 4 |
| Prueba verificable sin credenciales | 3 |
| Causa explicada, límites y limpieza | 3 |

---

← [Integrar una fuente GPS por HTTP](16-http.md) · [IoARR](README.md) · [Taller · Investigar una cámara sin datos](21-streaming.md) →
