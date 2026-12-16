# Retrouver la version précédente d’un objet

[IoARR](README.md) · **Français** · [English](../en/13-rustfs.md) · [Deutsch](../de/13-rustfs.md) · [Nederlands](../nl/13-rustfs.md) · [Español](../es/13-rustfs.md) · [Português](../pt/13-rustfs.md)

**B · 15 min** — Un traitement remplace une image. Pouvez-vous encore récupérer la version précédente ? Lancez le test depuis la racine du dépôt avec Bash, OpenSSL et Docker. Il crée ses propres clés et volumes, puis supprime les volumes de test à la fin.

```bash
cd components/IoARRIoT
bash scripts/smoke-rustfs.sh
```

```mermaid
flowchart LR
  A["Client S3"] --> H["HAProxy · rustfs:9000"]
  H --> N1[(rustfs1)]
  H --> N2[(rustfs2)]
  H --> N3[(rustfs3)]
  H --> N4[(rustfs4)]
  P[Prometheus] --> X["Métriques · 8405"]
  X --> H
```

## Lire le test comme une expérience

| Étape | Observation attendue |
| --- | --- |
| `rustfs-init` | 8 buckets, dont 6 avec versionnement |
| `put-object` × 2 | Même clé, deux identifiants de version distincts |
| `get-object --version-id` | `first` |
| `get-object` | `second` |

La clé de test est `media-derived/test.txt`. Dans `scripts/smoke-rustfs.sh`, repérez le premier identifiant conservé avant le second envoi. Le succès se termine par `RustFS S3 bucket and object version checks passed.`

## Inspecter les quatre nœuds

Pour poursuivre avec des volumes persistants, préparez le fichier local à l’étape 1 du tutoriel Flink. Depuis `components/IoARRIoT`, exécutez les deux blocs suivants dans le même terminal.

```bash
iot() { docker compose -f docker-compose.yml -f docker-compose.dev.yml "$@"; }
iot up -d --wait rustfs
iot run --rm --no-deps -T rustfs-init
iot ps
curl -fsS http://127.0.0.1:9000/health/ready
```

```bash
iot exec -T rustfs wget -qO- http://127.0.0.1:8405/metrics \
  | grep '^haproxy_server_status{' | grep 'state="UP"'
```

Chaque série `UP` doit valoir 1. Ouvrez `http://127.0.0.1:9001/rustfs/console/` avec les clés locales. Les quatre volumes partagent un hôte. Une panne de cet hôte les affecterait tous.

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml down
```

[Suivre un traitement Flink jusqu’au stockage](14-stream.md) · [TP 3 · Restaurer une version](32-storage.md)

---

← [Publier une position et une température](12-events.md) · [IoARR](README.md) · [Suivre un traitement Flink jusqu’au stockage](14-stream.md) →
