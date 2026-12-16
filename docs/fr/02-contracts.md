# Identité, validation et persistance

[ArchiDEAL](README.md) · **Français** · [English](../en/02-contracts.md) · [Deutsch](../de/02-contracts.md) · [Nederlands](../nl/02-contracts.md) · [Español](../es/02-contracts.md) · [Português](../pt/02-contracts.md)

## Identifiants et corrélation

| Champ | Exemple ou topic | Usage |
| --- | --- | --- |
| `device_id` | `b17` | Identifier la station dans le sujet MQTT |
| `message_id` | `b17-t-72` | Conserver la même valeur lors d’une retransmission |
| `event_id` | `raw.sensor` | Suivre l’événement normalisé produit par le pont |
| `source_event_id` | `features.events` | Relier une sortie Flink à sa source |

## De la livraison à l’écriture

```mermaid
sequenceDiagram
    participant M as MQTT
    participant B as DEALIoT
    participant K as Kafka
    participant C as DEALData
    M->>B: PUBLISH QoS 1
    B->>K: raw.gps / raw.sensor
    K-->>B: Confirmation Kafka
    B-->>M: PUBACK
    K->>C: Événement normalisé
    C->>C: Transaction PostgreSQL
    C-->>K: Validation de la position
```

Le pont tient compte de l’appareil et du sujet pour délimiter le `message_id`. Une coupure après la confirmation Kafka peut provoquer une nouvelle livraison. DEALData recherche d’abord le couple `source + event_id`, puis l’empreinte du contenu normalisé. Les entrées HTTP et Kafka partagent la logique d’écriture.

## Diagnostic par couche

- `raw.gps` → `/dealdata/gps/api/wildfi/gps/` · `latitude`, `longitude`
- `raw.sensor` → `/dealdata/sensor/api/wildfi/sensor/` · `sensor_type`, `value`, `unit`
- `dlq.events` → `errors`, `mqtt_topic`, `device_id`

Dans la file des rejets, relevez les champs absents et la version du schéma. Reproduisez le défaut avec une copie fictive. Pour une nouvelle mesure, attribuez un nouvel identifiant source. Pour un rejeu, réutilisez le message d’origine.

[Publier une position et une température](12-events.md) · [Suivre un traitement Flink jusqu’au stockage](14-stream.md)

---

← [Où passe une mesure de température ?](01-architecture.md) · [ArchiDEAL](README.md) · [Accès, routes et isolation](03-access.md) →
