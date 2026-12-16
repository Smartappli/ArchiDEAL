# Inspecionar o Kubernetes sem implementar

[IoARR](README.md) · [Français](../fr/15-render.md) · [English](../en/15-render.md) · [Deutsch](../de/15-render.md) · [Nederlands](../nl/15-render.md) · [Español](../es/15-render.md) · **Português**

**C · 20 min** — Que recursos criaria o Kubernetes se instalasse este exemplo? Pode consultar a lista completa no seu computador. Os domínios e o identificador da versão são fictícios.

Instale o Python, o PyYAML, o Make e o `kubectl`. Reserve `build/production-example` para este exercício. O comando substitui o conteúdo da pasta.

## 1. Crie o inventário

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

Localize o nome do Ingress, as políticas de rede e os objetos `ExternalSecret`. Consulte apenas nomes e referências. Guarde os valores reais no gestor de segredos.

## 2. Compare o resultado final

```bash
kubectl kustomize build/production-example/overlays/production > build/lab-manifests.yaml
grep -E '^kind: (NetworkPolicy|Ingress|ExternalSecret|PodDisruptionBudget)' build/lab-manifests.yaml
```

| Tipo | Quantidade observada | Questão para revisão |
| --- | --- | --- |
| Ingress | 1 | Qual é o nome abrangido pelo certificado? |
| ExternalSecret | 3 | Quem pode ler a referência? |
| NetworkPolicy | 27 | Que origem pode aceder ao APISIX? |
| PodDisruptionBudget | 13 | O que fica disponível durante a drenagem? |

As contagens correspondem ao exemplo verificado. Explique diferenças com base nos ficheiros. A geração local não contacta o cluster nem comprova o acesso OIDC ou a recuperação de dados.

[Preparar uma decisão de entrada em serviço](05-production.md) · [Workshop · Decidir quando retomar o serviço](22-recovery.md) · [Exercício 6 · Escolher um ponto de recuperação](35-release.md)

---

← [Acompanhar uma tarefa Flink até ao armazenamento](14-stream.md) · [IoARR](README.md) · [Integrar uma fonte GPS por HTTP](16-http.md) →
