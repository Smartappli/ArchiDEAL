# Inspect Kubernetes without deploying

[IoARR](README.md) · [Français](../fr/15-render.md) · **English** · [Deutsch](../de/15-render.md) · [Nederlands](../nl/15-render.md) · [Español](../es/15-render.md) · [Português](../pt/15-render.md)

**C · 20 min** — What would Kubernetes create if you deployed this example? You can inspect the complete resource list on your computer. The domains and release ID are examples.

Install Python, PyYAML, Make and `kubectl`. Keep `build/production-example` for this exercise alone. The command replaces its contents.

## 1. Build the inventory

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

Find the Ingress name, network policies and `ExternalSecret` objects. Inspect names and references only. Keep real values in the secret manager.

## 2. Compare the final output

```bash
kubectl kustomize build/production-example/overlays/production > build/lab-manifests.yaml
grep -E '^kind: (NetworkPolicy|Ingress|ExternalSecret|PodDisruptionBudget)' build/lab-manifests.yaml
```

| Kind | Observed count | Review question |
| --- | --- | --- |
| Ingress | 1 | Which name does the certificate cover? |
| ExternalSecret | 3 | Who can read the reference? |
| NetworkPolicy | 27 | Which source can reach APISIX? |
| PodDisruptionBudget | 13 | What remains available during a drain? |

These counts describe the checked example. Explain differences from the files. Local rendering contacts no cluster and proves neither OIDC access nor data recovery.

[Prepare a release decision](05-production.md) · [Workshop · Decide when to resume service](22-recovery.md) · [Lab 6 · Select a recovery point](35-release.md)

---

← [Trace a Flink job to storage](14-stream.md) · [IoARR](README.md) · [Integrate a GPS source over HTTP](16-http.md) →
