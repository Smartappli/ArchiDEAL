# Bewaking van browser tot PostgreSQL

[ArchiDEAL](README.md) · [Français](../fr/04-operations.md) · [English](../en/04-operations.md) · [Deutsch](../de/04-operations.md) · **Nederlands** · [Español](../es/04-operations.md) · [Português](../pt/04-operations.md)

## Doelen over 30 dagen

| Indicator | Doel | Verantwoordelijke |
| --- | --- | --- |
| Beschikbaarheid APISIX | 99.9 % | Platform |
| API-latentie | p95 < 750 ms | Platform |
| Aflevering MQTT → Kafka | 99.9 % | Inname |
| Eerste opslag | p95 < 60 s | Gegevens |
| Kafka-achterstand in tijd | p95 < 60 s | Gegevens |
| Afwijzingen | < 0.5 % | Contracten |

Kalibreer de doelen in de testomgeving. Scheid synthetisch verkeer. Herstarts zetten tellers terug en herleveringen voegen niet altijd metingen toe.

## Volgorde van onderzoek

```mermaid
flowchart TD
  X["Leesfout"] --> A["Ingress · OIDC · APISIX"]
  Y["Ontbrekende meting"] --> B["MQTT · Kafka"]
  B --> C["Afwijzingen en klokken"]
  C --> D["Consumer en database"]
  A --> Z["Eindlezing controleren"]
  D --> Z
```

1. `apisix_http_status` · Deel 5xx door de som van 2xx, 3xx en 5xx. Snelle uitputting geldt bij 7,2% over 5 min en 1 uur, trage bij 0,75% over 1 en 24 uur.

2. `dealiot_bridge_received_total` / `dealiot_bridge_forwarded_total` · Vergelijk beide tellers over dezelfde periode. Controleer de brokers voordat u de brug herstart.

3. `dealdata_consumer_event_age_seconds` · Controleer brontijd, achterstand per partitie en schrijffouten. Bewaar UTC-interval, versie en een geslaagde lezing na herstel.

[Practicum 4 · Een foutbudget berekenen](33-budget.md) · [Practicum 5 · Actualiteit meten](34-lag.md) · [Problemen per symptoom oplossen](42-troubleshooting.md)

---

← [Toegang, routes en isolatie](03-access.md) · [ArchiDEAL](README.md) · [Een productiebesluit voorbereiden](05-production.md) →
