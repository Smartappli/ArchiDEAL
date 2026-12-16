# Inspeccionar Kubernetes sin desplegar

[IoARR](README.md) · [Français](../fr/15-render.md) · [English](../en/15-render.md) · [Deutsch](../de/15-render.md) · [Nederlands](../nl/15-render.md) · **Español** · [Português](../pt/15-render.md)

**C · 20 min** — ¿Qué recursos crearía Kubernetes si desplegaras este ejemplo? Puedes consultar la lista completa en tu equipo. Los dominios y el identificador de versión son ficticios.

Instala Python, PyYAML, Make y `kubectl`. Reserva `build/production-example` para este ejercicio. El comando reemplaza el contenido de ese directorio.

## 1. Crea el inventario

```bash
make production-example-validate
find build/production-example -type f | sort
```

```bash
python - <<'PY'
from pathlib import Path
import yaml
root = Path("build/production-example")
for name in ("base/workloads.yaml", "base/network-policies.yaml",
             "overlays/production/ingress.yaml", "overlays/production/external-secrets.yaml"):
    items = [row for row in yaml.safe_load_all((root / name).read_text()) if row]
    assert items, name
    for row in items:
        print(row["kind"], row["metadata"]["name"])
PY
```

Localiza el nombre del Ingress, las políticas de red y los objetos `ExternalSecret`. Consulta solo nombres y referencias. Conserva los valores reales en el gestor de secretos.

## 2. Compara el resultado final

```bash
kubectl kustomize build/production-example/overlays/production > build/lab-manifests.yaml
grep -E '^kind: (NetworkPolicy|Ingress|ExternalSecret|PodDisruptionBudget)' build/lab-manifests.yaml
```

| Tipo | Cantidad observada | Pregunta de revisión |
| --- | --- | --- |
| Ingress | 1 | ¿Qué nombre cubre el certificado? |
| ExternalSecret | 3 | ¿Quién puede leer la referencia? |
| NetworkPolicy | 27 | ¿Qué origen puede acceder a APISIX? |
| PodDisruptionBudget | 13 | ¿Qué queda disponible durante el drenaje? |

Los recuentos corresponden al ejemplo verificado. Explica las diferencias a partir de los archivos. El proceso local no contacta con el clúster ni demuestra acceso OIDC o recuperación de datos.

[Preparar una decisión de puesta en servicio](05-production.md) · [Taller · Decidir cuándo reanudar el servicio](22-recovery.md) · [Práctica 6 · Elegir un punto de recuperación](35-release.md)

---

← [Seguir un trabajo de Flink hasta el almacenamiento](14-stream.md) · [IoARR](README.md) · [Integrar una fuente GPS por HTTP](16-http.md) →
