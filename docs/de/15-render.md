# Kubernetes ohne Bereitstellung prüfen

[IoARR](README.md) · [Français](../fr/15-render.md) · [English](../en/15-render.md) · **Deutsch** · [Nederlands](../nl/15-render.md) · [Español](../es/15-render.md) · [Português](../pt/15-render.md)

**C · 20 Min.** — Welche Ressourcen würde Kubernetes für dieses Beispiel anlegen? Die vollständige Liste können Sie auf Ihrem Rechner prüfen. Die Domänen und die Release-ID sind Beispiele.

Installieren Sie Python, PyYAML, Make und `kubectl`. Verwenden Sie `build/production-example` nur für diese Übung. Der Befehl ersetzt den Inhalt des Verzeichnisses.

## 1. Bestand erfassen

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

Suchen Sie Ingress-Namen, Netzwerkrichtlinien und `ExternalSecret`-Objekte. Lesen Sie nur Namen und Referenzen. Echte Werte bleiben im Secret-Manager.

## 2. Endergebnis vergleichen

```bash
kubectl kustomize build/production-example/overlays/production > build/lab-manifests.yaml
grep -E '^kind: (NetworkPolicy|Ingress|ExternalSecret|PodDisruptionBudget)' build/lab-manifests.yaml
```

| Typ | Gezählt | Prüffrage |
| --- | --- | --- |
| Ingress | 1 | Für welchen Namen gilt das Zertifikat? |
| ExternalSecret | 3 | Wer darf die Referenz lesen? |
| NetworkPolicy | 27 | Welche Quelle erreicht APISIX? |
| PodDisruptionBudget | 13 | Was bleibt beim Leeren eines Knotens verfügbar? |

Diese Zahlen gelten für das geprüfte Beispiel. Erklären Sie Abweichungen anhand der Dateien. Das lokale Rendern kontaktiert keinen Cluster und belegt weder OIDC-Zugriff noch Datenwiederherstellung.

[Produktionsfreigabe vorbereiten](05-production.md) · [Workshop · Wiederanlauf freigeben](22-recovery.md) · [Übung 6 · Wiederherstellungspunkt wählen](35-release.md)

---

← [Einen Flink-Job bis zum Speicher verfolgen](14-stream.md) · [IoARR](README.md) · [GPS-Quelle per HTTP anbinden](16-http.md) →
