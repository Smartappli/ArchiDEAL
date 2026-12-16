# Een eerdere objectversie terughalen

[IoARR](README.md) · [Français](../fr/13-rustfs.md) · [English](../en/13-rustfs.md) · [Deutsch](../de/13-rustfs.md) · **Nederlands** · [Español](../es/13-rustfs.md) · [Português](../pt/13-rustfs.md)

**B · 15 min** — Een verwerkingstaak vervangt een afbeelding. Kunt u de vorige versie nog ophalen? Start de test vanuit de hoofdmap van de repository met Bash, OpenSSL en Docker. De test maakt eigen sleutels en volumes aan en verwijdert de testvolumes na afloop.

```bash
cd components/IoARRIoT
bash scripts/smoke-rustfs.sh
```

```mermaid
flowchart LR
  A["S3-client"] --> H["HAProxy · rustfs:9000"]
  H --> N1[(rustfs1)]
  H --> N2[(rustfs2)]
  H --> N3[(rustfs3)]
  H --> N4[(rustfs4)]
  P[Prometheus] --> X["Meetwaarden · 8405"]
  X --> H
```

## Lees de test als experiment

| Stap | Verwachting |
| --- | --- |
| `rustfs-init` | 8 buckets, 6 met versiebeheer |
| `put-object` × 2 | Dezelfde sleutel, twee versie-ID’s |
| `get-object --version-id` | `first` |
| `get-object` | `second` |

De testsleutel is `media-derived/test.txt`. Zoek in `scripts/smoke-rustfs.sh` de ID die vóór de tweede upload is opgeslagen. Bij succes verschijnt `RustFS S3 bucket and object version checks passed.`

## Bekijk de vier knooppunten

Maak voor blijvende volumes het lokale bestand uit stap 1 van de Flink-handleiding. Voer beide blokken in dezelfde terminal uit vanuit `components/IoARRIoT`.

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

Elke `UP`-reeks moet 1 zijn. Open `http://127.0.0.1:9001/rustfs/console/` met de lokale sleutels. De vier volumes delen één host. Een hoststoring raakt alle vier.

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml down
```

[Volg een Flink-taak tot de opslag](14-stream.md) · [Practicum 3 · Een versie herstellen](32-storage.md)

---

← [Een positie en een temperatuur publiceren](12-events.md) · [IoARR](README.md) · [Volg een Flink-taak tot de opslag](14-stream.md) →
