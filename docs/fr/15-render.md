# Examiner Kubernetes sans rien déployer

[IoARR](README.md) · **Français** · [English](../en/15-render.md) · [Deutsch](../de/15-render.md) · [Nederlands](../nl/15-render.md) · [Español](../es/15-render.md) · [Português](../pt/15-render.md)

**C · 20 min** — Quelles ressources Kubernetes créerait-il pour cet exemple ? Vous pouvez consulter l’inventaire complet sur votre poste. Les domaines et l’identifiant de version sont fictifs.

Installez Python, PyYAML, Make et `kubectl`. Réservez `build/production-example` à cet exercice. La commande en remplace le contenu.

## 1. Construire l’inventaire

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

Repérez le nom de l’Ingress, les politiques réseau et les objets `ExternalSecret`. Lisez uniquement les noms et les références. Gardez les valeurs réelles dans le gestionnaire de secrets.

## 2. Comparer le résultat final

```bash
kubectl kustomize build/production-example/overlays/production > build/lab-manifests.yaml
grep -E '^kind: (NetworkPolicy|Ingress|ExternalSecret|PodDisruptionBudget)' build/lab-manifests.yaml
```

| Type | Nombre observé | Question de revue |
| --- | --- | --- |
| Ingress | 1 | Quel nom couvre le certificat ? |
| ExternalSecret | 3 | Qui peut lire la référence ? |
| NetworkPolicy | 27 | Quelle source peut joindre APISIX ? |
| PodDisruptionBudget | 13 | Quelle disponibilité reste lors d’un drainage ? |

Ces nombres décrivent l’exemple vérifié. Justifiez les écarts par le contenu des fichiers. Le rendu local ne contacte aucun cluster et ne démontre ni l’accès OIDC ni la restauration des données.

[Préparer une décision de mise en service](05-production.md) · [Atelier · Décider de la reprise après une panne](22-recovery.md) · [TP 6 · Choisir un point de reprise](35-release.md)

---

← [Suivre un traitement Flink jusqu’au stockage](14-stream.md) · [IoARR](README.md) · [Intégrer une source GPS par HTTP](16-http.md) →
