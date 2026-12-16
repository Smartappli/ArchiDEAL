# Diagnóstico por síntoma

[IoARR](README.md) · [Français](../fr/42-troubleshooting.md) · [English](../en/42-troubleshooting.md) · [Deutsch](../de/42-troubleshooting.md) · [Nederlands](../nl/42-troubleshooting.md) · **Español** · [Português](../pt/42-troubleshooting.md)

Elige una medición que falte. Anota el identificador, el entorno, el servicio y la hora en UTC. Busca el primer error de ese intervalo. Antes de compartir un fragmento del registro, retira los secretos, las cookies y los datos personales.

```bash
docker compose config --services
docker compose ps --all
docker compose logs --tail 50 --timestamps apisix mqtt-kafka-bridge
```

| Síntoma | Comprobación y acción |
| --- | --- |
| A · `.env already exists` | Conserva el archivo. Compara los nombres y ejecuta `make config`. |
| A · `Exited (0)` | Comprueba el éxito de `apisix-bootstrap` y `kafka-init` en los registros. Estas tareas terminan normalmente. |
| A · `502 / 503` | Revisa servicio de destino, DNS y prefijo. Consulta `docker compose logs --tail 60 apisix`. |
| A · `403` | Identifica ruta y rol. Una colección protegida debe rechazar lecturas anónimas. |
| A · `412` | Recarga la revisión, compara y combina manualmente. |
| B · `AccessDenied` | Comprueba ambas claves RustFS, reloj y host firmado. Distingue la API 9000 y la consola 9001. |
| B · `completed = 0` | Espera los dos TaskManagers. Revisa `rustfs-init`, el bucket y la última excepción. |
| C · `NO-GO` | Registra la prueba pendiente y el responsable. Verifica de nuevo la versión firmada. |

## Reproducir y cerrar

Repite el escenario y compara la misma medición antes y después. Guarda commit, resultados y límites. Una cola vacía tras reiniciar no demuestra entrega.

[Primera sesión local](10-start.md) · [Seguir un trabajo de Flink hasta el almacenamiento](14-stream.md) · [Supervisar del navegador a PostgreSQL](04-operations.md)

---

← [Copia y recuperación](41-recovery.md) · [IoARR](README.md) · [Responder a las 25 alertas de Kubernetes](43-alerts.md) →
