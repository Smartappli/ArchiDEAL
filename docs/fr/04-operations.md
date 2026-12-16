# Superviser du navigateur à PostgreSQL

[IoARR](README.md) · **Français** · [English](../en/04-operations.md) · [Deutsch](../de/04-operations.md) · [Nederlands](../nl/04-operations.md) · [Español](../es/04-operations.md) · [Português](../pt/04-operations.md)

La page s’affiche vite, mais B17 indique encore la température d’hier. Vérifiez d’abord quand la dernière mesure a été prise. Le tableau vous indique quelle équipe contacter pour localiser le retard.

## Objectifs sur 30 jours glissants

| Indicateur | Cible | Responsable |
| --- | --- | --- |
| Disponibilité APISIX | 99.9 % | Plateforme |
| Latence API | p95 < 750 ms | Plateforme |
| Livraison MQTT → Kafka | 99.9 % | Acquisition |
| Première persistance | p95 < 60 s | Données |
| Âge du retard Kafka | p95 < 60 s | Données |
| Rejets | < 0.5 % | Contrats |

Ces cibles demandent des mesures en préproduction. Séparez le trafic synthétique. Un redémarrage remet des compteurs à zéro et les retransmissions peuvent augmenter les livraisons sans ajouter de mesure.

## Ordre d’investigation

```mermaid
flowchart TD
  X["Échec de lecture"] --> A["Ingress · OIDC · APISIX"]
  Y["Mesure absente"] --> B["MQTT · Kafka"]
  B --> C["Rejets et horloges"]
  C --> D["Consommateur et base"]
  A --> Z["Vérifier la lecture finale"]
  D --> Z
```

1. `apisix_http_status` · Calculez la proportion de 5xx parmi 2xx, 3xx et 5xx. Une alerte rapide exige 7,2 % sur 5 min et 1 h. Pour une dégradation lente, comparez 0,75 % sur 1 h et 24 h.

2. `ioarriot_bridge_received_total` / `ioarriot_bridge_forwarded_total` · Comparez les variations sur la même période. Vérifiez la disponibilité des courtiers avant de relancer le pont.

3. `ioarrdata_consumer_event_age_seconds` · Contrôlez l’heure source, le retard par partition et les erreurs d’insertion. Archivez la plage UTC et l’identifiant du déploiement avec une lecture réussie après correction.

[TP 4 · Calculer un budget d’erreurs](33-budget.md) · [TP 5 · Mesurer la fraîcheur](34-lag.md) · [Dépanner par symptôme](42-troubleshooting.md)

---

← [Accès, routes et isolation](03-access.md) · [IoARR](README.md) · [Préparer une décision de mise en service](05-production.md) →
