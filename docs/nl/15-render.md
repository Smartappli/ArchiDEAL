# Kubernetes onderzoeken zonder uitrol

[ArchiDEAL](README.md) · [Français](../fr/15-render.md) · [English](../en/15-render.md) · [Deutsch](../de/15-render.md) · **Nederlands** · [Español](../es/15-render.md) · [Português](../pt/15-render.md)

**C · 20 min** — Installeer Python, PyYAML, Make en `kubectl`. De uitvoer bevat voorbeelddomeinen en een testversie. Reserveer `build/production-example` voor deze oefening omdat de map wordt herschreven.

## 1. Maak de inventaris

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

Zoek de Ingress-naam, netwerkregels en `ExternalSecret`-objecten. Bekijk alleen namen en verwijzingen. Bewaar echte waarden in het geheimenbeheer.

## 2. Vergelijk het eindresultaat

```bash
kubectl kustomize build/production-example/overlays/production > build/lab-manifests.yaml
grep -E '^kind: (NetworkPolicy|Ingress|ExternalSecret|PodDisruptionBudget)' build/lab-manifests.yaml
```

| Soort | Geteld | Controlevraag |
| --- | --- | --- |
| Ingress | 1 | Welke naam dekt het certificaat? |
| ExternalSecret | 3 | Wie kan de verwijzing lezen? |
| NetworkPolicy | 27 | Welke bron bereikt APISIX? |
| PodDisruptionBudget | 13 | Wat blijft beschikbaar bij een drain? |

De aantallen horen bij het gecontroleerde voorbeeld. Verklaar afwijkingen aan de hand van de bestanden. Lokale generatie maakt geen clusterverbinding en bewijst geen OIDC-toegang of gegevensherstel.

[Een productiebesluit voorbereiden](05-production.md) · [Workshop · Beslissen over dienstherstel](22-recovery.md) · [Practicum 6 · Een herstelpunt kiezen](35-release.md)

---

← [Volg een Flink-taak tot de opslag](14-stream.md) · [ArchiDEAL](README.md) · [Een gps-bron koppelen via HTTP](16-http.md) →
