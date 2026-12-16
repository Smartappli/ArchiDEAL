# Frühere Objektversion abrufen

[IoARR](README.md) · [Français](../fr/13-rustfs.md) · [English](../en/13-rustfs.md) · **Deutsch** · [Nederlands](../nl/13-rustfs.md) · [Español](../es/13-rustfs.md) · [Português](../pt/13-rustfs.md)

**B · 15 Min.** — Ein Verarbeitungsschritt ersetzt ein Bild. Können Sie die vorherige Version noch abrufen? Starten Sie den Test mit Bash, OpenSSL und Docker im Hauptverzeichnis des Repositorys. Er erzeugt eigene Schlüssel und Volumes und entfernt die Testvolumes am Ende.

```bash
cd components/IoARRIoT
bash scripts/smoke-rustfs.sh
```

```mermaid
flowchart LR
  A["S3-Client"] --> H["HAProxy · rustfs:9000"]
  H --> N1[(rustfs1)]
  H --> N2[(rustfs2)]
  H --> N3[(rustfs3)]
  H --> N4[(rustfs4)]
  P[Prometheus] --> X["Metriken · 8405"]
  X --> H
```

## Test als Experiment verstehen

| Schritt | Erwartung |
| --- | --- |
| `rustfs-init` | 8 Buckets, 6 mit Versionierung |
| `put-object` × 2 | Gleicher Schlüssel, zwei Versions-IDs |
| `get-object --version-id` | `first` |
| `get-object` | `second` |

Der Testschlüssel ist `media-derived/test.txt`. Suchen Sie in `scripts/smoke-rustfs.sh` die vor dem zweiten Upload gespeicherte ID. Erfolgsmeldung: `RustFS S3 bucket and object version checks passed.`

## Vier Knoten prüfen

Für dauerhafte Volumes erstellen Sie die lokale Datei nach Schritt 1 der Flink-Anleitung. Führen Sie beide Blöcke in `components/IoARRIoT` im selben Terminal aus.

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

Jede `UP`-Reihe sollte 1 anzeigen. Öffnen Sie `http://127.0.0.1:9001/rustfs/console/` mit den lokalen Schlüsseln. Alle vier Volumes liegen auf einem Host und fallen bei dessen Ausfall gemeinsam aus.

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml down
```

[Einen Flink-Job bis zum Speicher verfolgen](14-stream.md) · [Übung 3 · Version wiederherstellen](32-storage.md)

---

← [Position und Temperatur senden](12-events.md) · [IoARR](README.md) · [Einen Flink-Job bis zum Speicher verfolgen](14-stream.md) →
