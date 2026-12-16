# Recuperar uma versão anterior de um objeto

[IoARR](README.md) · [Français](../fr/13-rustfs.md) · [English](../en/13-rustfs.md) · [Deutsch](../de/13-rustfs.md) · [Nederlands](../nl/13-rustfs.md) · [Español](../es/13-rustfs.md) · **Português**

**B · 15 min** — Um processo substitui uma imagem. Ainda consegue recuperar a versão anterior? Execute o teste a partir da raiz do repositório com o Bash, o OpenSSL e o Docker. O teste cria as suas próprias chaves e volumes e remove os volumes de teste no fim.

```bash
cd components/IoARRIoT
bash scripts/smoke-rustfs.sh
```

```mermaid
flowchart LR
  A["Cliente S3"] --> H["HAProxy · rustfs:9000"]
  H --> N1[(rustfs1)]
  H --> N2[(rustfs2)]
  H --> N3[(rustfs3)]
  H --> N4[(rustfs4)]
  P[Prometheus] --> X["Métricas · 8405"]
  X --> H
```

## Interprete o teste como experiência

| Passo | Resultado esperado |
| --- | --- |
| `rustfs-init` | 8 buckets, 6 com versões |
| `put-object` × 2 | Mesma chave, dois identificadores de versão |
| `get-object --version-id` | `first` |
| `get-object` | `second` |

A chave é `media-derived/test.txt`. Em `scripts/smoke-rustfs.sh` localize o identificador guardado antes do segundo envio. O teste termina com `RustFS S3 bucket and object version checks passed.`

## Inspecione os quatro nós

Para volumes persistentes prepare o ficheiro local do passo 1 do tutorial de Flink. Execute os dois blocos no mesmo terminal em `components/IoARRIoT`.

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

Cada série `UP` deve valer 1. Abra `http://127.0.0.1:9001/rustfs/console/` com as chaves locais. Os quatro volumes partilham um anfitrião. Uma falha deste afeta todos.

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml down
```

[Acompanhar uma tarefa Flink até ao armazenamento](14-stream.md) · [Exercício 3 · Recuperar uma versão](32-storage.md)

---

← [Publicar uma posição e uma temperatura](12-events.md) · [IoARR](README.md) · [Acompanhar uma tarefa Flink até ao armazenamento](14-stream.md) →
