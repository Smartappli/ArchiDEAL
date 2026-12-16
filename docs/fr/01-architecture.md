# Où passe une mesure de température ?

[ArchiDEAL](README.md) · **Français** · [English](../en/01-architecture.md) · [Deutsch](../de/01-architecture.md) · [Nederlands](../nl/01-architecture.md) · [Español](../es/01-architecture.md) · [Português](../pt/01-architecture.md)

À 09 h 00, la station B17 mesure 21,5 °C. Deux chemins se croisent quand une personne consulte cette mesure. Suivez d’abord le message, puis la requête du navigateur.

```mermaid
flowchart LR
  D["Capteur B17"] --> M[VerneMQ]
  M --> B["Passerelle DEALIoT"]
  B --> K["Kafka · raw.sensor"]
  K --> C["Consommateur Sensor"]
  C --> P[(PostgreSQL 19)]
  U["Navigateur"] --> A[APISIX]
  A --> I[DEALInterface]
  A --> H[DEALHost]
  A --> R["Registre DEALIoT"]
  A --> S[DEALData Sensor]
  S --> P
```

## Qui fait quoi ?

| Composant | Responsabilité | Point d’observation |
| --- | --- | --- |
| DEALIoT | Identité des appareils et passage de MQTT à Kafka | `/dealiot/api/devices` |
| DEALData | Services Core, GPS et Sensor avec espaces de données distincts | `/dealdata/sensor/health/ready/` |
| DEALHost | Catalogue des modules, versions, état et publication de routes | `/dealhost/api/gateway/health/ready/` |
| DEALInterface | Interface React servie sous la même origine que les API | `/` |

## Choisir un environnement

- **A · `compose.yaml`** — Intégrer les quatre composants sur un poste. Seul APISIX publie un port. Utilisez A pour le registre et la persistance GPS.
- **B · `components/DEALIoT`** — Tester Flink, RustFS, Apicurio et Kafka à plusieurs courtiers. B dispose de son propre `.env` et de ses propres volumes. Arrêtez A avant d’exécuter B.
- **C · `deploy/kubernetes`** — Préparer une plateforme privée pour les opérateurs d’une seule organisation. Les services de données sont externes. Le parcours de formation s’arrête au rendu local.

[Première visite en local](10-start.md) · [Suivre un traitement Flink jusqu’au stockage](14-stream.md) · [Examiner Kubernetes sans rien déployer](15-render.md)

---

← [ArchiDEAL](README.md) · [ArchiDEAL](README.md) · [Identité, validation et persistance](02-contracts.md) →
