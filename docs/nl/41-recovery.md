# Back-up en herstel

[ArchiDEAL](README.md) · [Français](../fr/41-recovery.md) · [English](../en/41-recovery.md) · [Deutsch](../de/41-recovery.md) · **Nederlands** · [Español](../es/41-recovery.md) · [Português](../pt/41-recovery.md)

RPO begrenst aanvaardbaar gegevensverlies. RTO bepaalt de beoogde hersteltijd. Gebruik UTC. Deze doelen gelden voor Kubernetes.

| Dienst | RPO | RTO | Bewijs |
| --- | --- | --- | --- |
| PostgreSQL | 5 min | 60 min | Tijdstipherstel, revisies en intrekkingen gecontroleerd |
| Kafka | 5 min | 2 h | Partities, rechten en consumer-offsets |
| MQTT | 15 min | 60 min | Herverbinding en blijvende sessie |
| etcd | 1 h | 30 min | Momentopname en routeoverzicht |
| Valkey | 15 min | 30 min | Lezen, schrijven en nieuwe sessie |

## Volgorde van geïsoleerd herstel

```mermaid
flowchart TD
  A["Schrijfacties pauzeren"] --> B["DNS · KMS · OIDC"]
  B --> C[PostgreSQL] --> D[Kafka] --> E[MQTT]
  E --> F["Valkey · etcd"] --> G["Kubernetes-controllers"]
  G --> H["Diensten en routes"]
  H --> I["Controleer en heropen geleidelijk"]
```

1. Isoleer de oorspronkelijke schrijver om twee actieve locaties te vermijden. Bewaar kopieën, offsets, inventarissen en logs vóór wijzigingen.

2. Herstel geïsoleerd. Vergelijk opgeslagen ID’s met herhaalde gebeurtenissen. Controleer dynamische DEALHost-routes, sessies en beheerdersrechten afzonderlijk.

3. Test vóór heropening een leesactie en een gecontroleerde schrijfactie. Noteer verlies en duur. Oefen herstel maandelijks en regionaal herstel elk kwartaal.

**B · RustFS** — Kopieer versies, metadata en verwijdermarkeringen buiten de host. Bewaar alle bestanden waarnaar een Flink-savepoint verwijst. Test herstart vanaf de geïsoleerde kopie.

[Workshop · Beslissen over dienstherstel](22-recovery.md) · [Practicum 6 · Een herstelpunt kiezen](35-release.md)

---

← [Instellingen, versies en opdrachten](40-config.md) · [ArchiDEAL](README.md) · [Problemen per symptoom oplossen](42-troubleshooting.md) →
