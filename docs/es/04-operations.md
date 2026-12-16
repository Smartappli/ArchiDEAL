# Supervisar del navegador a PostgreSQL

[IoARR](README.md) · [Français](../fr/04-operations.md) · [English](../en/04-operations.md) · [Deutsch](../de/04-operations.md) · [Nederlands](../nl/04-operations.md) · **Español** · [Português](../pt/04-operations.md)

La página carga rápido, pero B17 aún muestra la temperatura de ayer. Comprueba primero cuándo se tomó la última medición. La tabla te indica a qué equipo acudir para localizar el retraso.

## Objetivos móviles a 30 días

| Indicador | Objetivo | Responsable |
| --- | --- | --- |
| Disponibilidad APISIX | 99.9 % | Plataforma |
| Latencia API | p95 < 750 ms | Plataforma |
| Entrega MQTT → Kafka | 99.9 % | Ingesta |
| Primera escritura | p95 < 60 s | Datos |
| Antigüedad del retraso Kafka | p95 < 60 s | Datos |
| Rechazos | < 0.5 % | Contratos |

Calibra estos objetivos en preproducción. Separa el tráfico sintético. Los reinicios ponen a cero los contadores y los reenvíos pueden aumentar entregas sin añadir mediciones.

## Orden de investigación

```mermaid
flowchart TD
  X["Error de lectura"] --> A["Ingress · OIDC · APISIX"]
  Y["Medición ausente"] --> B["MQTT · Kafka"]
  B --> C["Rechazos y relojes"]
  C --> D["Consumidor y base de datos"]
  A --> Z["Verificar la lectura final"]
  D --> Z
```

1. `apisix_http_status` · Divide 5xx entre la suma de 2xx, 3xx y 5xx. Consumo rápido al 7,2 % en 5 min y 1 h, lento al 0,75 % en 1 y 24 h.

2. `ioarriot_bridge_received_total` / `ioarriot_bridge_forwarded_total` · Compara ambos contadores en el mismo intervalo. Comprueba los brókeres antes de reiniciar el puente.

3. `ioarrdata_consumer_event_age_seconds` · Comprueba hora de origen, retraso por partición y fallos de inserción. Guarda intervalo UTC, versión y una lectura correcta tras la solución.

[Práctica 4 · Calcular un presupuesto de errores](33-budget.md) · [Práctica 5 · Medir la frescura de datos](34-lag.md) · [Diagnóstico por síntoma](42-troubleshooting.md)

---

← [Acceso, rutas y aislamiento](03-access.md) · [IoARR](README.md) · [Preparar una decisión de puesta en servicio](05-production.md) →
