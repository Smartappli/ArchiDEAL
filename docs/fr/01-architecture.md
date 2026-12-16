# Où passe une mesure de température ?

[IoARR](README.md) · **Français** · [English](../en/01-architecture.md) · [Deutsch](../de/01-architecture.md) · [Nederlands](../nl/01-architecture.md) · [Español](../es/01-architecture.md) · [Português](../pt/01-architecture.md)

Vous lisez 21,5 °C en face de B17. D’où vient cette valeur ? Partez du capteur sur le schéma et suivez la mesure envoyée à 9 h. Repartez ensuite du navigateur. Les deux chemins aboutissent à la même base de données.

```mermaid
flowchart LR
  D["Capteur B17"] --> M[VerneMQ]
  M --> B["Passerelle IoARRIoT"]
  B --> K["Kafka · raw.sensor"]
  K --> C["Consommateur Sensor"]
  C --> P[(PostgreSQL 19)]
  U["Navigateur"] --> A[APISIX]
  A --> I[IoARRInterface]
  A --> H[IoARRHost]
  A --> R["Registre IoARRIoT"]
  A --> S[IoARRData Sensor]
  S --> P
```

## Qui fait quoi ?

| Composant | Responsabilité | Point d’observation |
| --- | --- | --- |
| IoARRIoT | Identité des appareils et passage de MQTT à Kafka | `/ioarriot/api/devices` |
| IoARRData | Services Core, GPS et Sensor avec espaces de données distincts | `/ioarrdata/sensor/health/ready/` |
| IoARRHost | Catalogue des modules, versions, état et publication de routes | `/ioarrhost/api/gateway/health/ready/` |
| IoARRInterface | Interface React servie sous la même origine que les API | `/` |

## Choisir un environnement

- **A · `compose.yaml`** — Intégrer les quatre composants sur un poste. Seul APISIX publie un port. Utilisez A pour le registre et la persistance GPS.
- **B · `components/IoARRIoT`** — Tester Flink, RustFS, Apicurio et Kafka à plusieurs courtiers. B dispose de son propre `.env` et de ses propres volumes. Arrêtez A avant d’exécuter B.
- **C · `deploy/kubernetes`** — Préparer une plateforme privée pour les opérateurs d’une seule organisation. Les services de données sont externes. Le parcours de formation s’arrête au rendu local.

[Première visite en local](10-start.md) · [Suivre un traitement Flink jusqu’au stockage](14-stream.md) · [Examiner Kubernetes sans rien déployer](15-render.md)

---

← [IoARR](README.md) · [Identité, validation et persistance](02-contracts.md) →
