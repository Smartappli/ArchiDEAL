# IoARRIoT

[English](README.md) · **Français** · [Deutsch](README.de.md) · [Nederlands](README.nl.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![GitHub Pages](https://img.shields.io/badge/docs-IoARR-006451)](https://smartappli.github.io/IoARR/)

[IoARR](../../README.fr.md) · [Manuel](https://smartappli.github.io/IoARR/fr/) · [TP interactifs](https://smartappli.github.io/IoARR/lab.html#fr/34-lag)

Une station envoie une température, une balise transmet sa position GPS et une caméra signale un nouvel enregistrement. IoARRIoT vérifie que chaque message respecte son schéma, puis traite le flux. Il planifie aussi les tâches et conserve les traces qui permettent de remonter d’un jeu de données à ses sources. Les exemples couvrent la recherche en élevage, l’agriculture de précision et l’IoT industriel.

## Pourquoi choisir IoARRIoT

Avant de changer d’échelle, vérifiez qu’une source de terrain et un contrat d’événement permettent de reproduire un résultat utile pour une décision. Un pilote peut porter sur la télémétrie animale, le décodage WildFi, l’agriculture de précision, la sécurité industrielle, la publication de données scientifiques, le partage européen des données, l’hébergement géré ou l’intégration d’appareils et de plateformes.

## Prise en main rapide

1. [Catalogue de cas d’usage](docs/community/use-case-catalog.md) — vérifier l’adéquation.
2. [Comparaison des architectures](docs/community/architecture-comparison-guide.md) — comparer les solutions.
3. [Évaluation rapide](docs/community/quick-evaluation-path.md) — capturer le premier événement Kafka.
4. [Kit du référent interne](docs/community/internal-champion-kit.md) — présenter le projet en interne.
5. [Guide du projet pilote](docs/community/demo-pilot-playbook.md) — préparer un essai de 30 jours.
6. [Grille de validation du pilote](docs/community/validation-scorecard.md) — évaluer les résultats.
7. [Kit de lancement public](docs/community/public-launch-kit.md) — publier les résultats, témoignages ou notes d’intégration validés.

## Périmètre de la plateforme

| Domaine | Rôle | Composants principaux |
| --- | --- | --- |
| Ingestion | Réception MQTT sécurisée et routage Kafka | VerneMQ, MQTT → Kafka (Rust) |
| Événements | Transport durable et gestion des schémas | Kafka KRaft, Apicurio Registry |
| Stockage objet | Médias bruts et dérivés | RustFS S3 en local, S3 géré en production |
| Traitement | Flux, extraction de caractéristiques, rejeu et reprise d’historique | Flink Kubernetes Operator, Beam, Airflow |
| SQL | État opérationnel et mutualisation des connexions | TimescaleDB, Patroni, HAProxy, PgBouncer |
| Exploitation | Supervision, pilotage et preuves de conformité | Prometheus, Grafana, Management Console |

## Site web et adoption

- [Site public](https://smartappli.io/)
- [Dépôt du site web](https://github.com/Smartappli/DEALWebsite)
- [Guide d’adoption](docs/community/adoption-playbook.md)
- [Diffusion de l’architecture](docs/community/architecture-popularity-playbook.md)
- [Plan de visibilité sur GitHub](docs/community/github-star-growth-plan.md)
- [Catalogue de cas d’usage](docs/community/use-case-catalog.md)
- [Évaluation rapide](docs/community/quick-evaluation-path.md)
- [Comparaison des architectures](docs/community/architecture-comparison-guide.md)
- [Kit du référent interne](docs/community/internal-champion-kit.md)
- [Kit de lancement public](docs/community/public-launch-kit.md)
- [Première discussion GitHub](docs/community/first-github-discussion.md)
- [Étapes d’adoption](docs/community/adoption-funnel.md)
- [Lancement de la communauté d’utilisateurs](docs/community/user-community-launch-plan.md)
- [Guide de prise en main](docs/community/user-onboarding-guide.md)
- [Rendez-vous de la communauté](docs/community/community-rituals.md)
- [Suivi des retours utilisateurs](docs/community/user-feedback-loop.md)
- [Guide de la communauté de développement](docs/community/developer-community-playbook.md)
- [Accueil des contributeurs](docs/community/contributor-onboarding.md)
- [Gouvernance de la communauté](docs/community/community-governance.md)
- [Sujets pour lancer les échanges](docs/community/seed-discussions.md)
- [Guide du projet pilote](docs/community/demo-pilot-playbook.md)
- [Guide des partenaires d’intégration](docs/community/integration-partner-guide.md)
- [Grille de validation du pilote](docs/community/validation-scorecard.md)
- [Modèle de retour d’expérience](docs/community/adopter-story-template.md)
- [Discussions communautaires](https://github.com/Smartappli/IoARR/discussions)
- [Feuille de route](ROADMAP.md)
- [Politique d’assistance](SUPPORT.md)
- [Références publiques](ADOPTERS.md)

Validez le test local avant le pilote de 30 jours. Retenez une source et un résultat puis appliquez les protections de production. Posez vos questions dans GitHub Discussions, réservez les tickets aux anomalies confirmées ou changements définis et utilisez le modèle de retour du pilote. Transformez les questions récurrentes en documentation ou en tests.

## Architecture

```mermaid
flowchart LR
  Device["Appareils IoT"] --> MQTT["Courtier MQTT"]
  Media["Producteurs de médias"] --> S3["Stockage objet compatible S3"]
  MQTT --> Bridge["Passerelle MQTT-Kafka"]
  Bridge --> Kafka[(Kafka)]
  S3 --> Kafka
  Registry[Apicurio Registry] -. "Gestion des schémas" .-> Kafka
  Kafka --> Flink["Tâche gérée par Flink Operator"]
  Flink --> Derived[(features.events / state.latest)]
  Kafka --> Beam["Pipelines Beam"]
  Airflow["Orchestration Airflow"] --> S3
  Airflow --> Kafka
  Kafka --> State[("TimescaleDB et stockage en aval")]
  Prometheus[Prometheus] --> Grafana[Grafana]
  Console["Console de gestion"] --> Airflow
  Console --> Registry
  Console --> Flink
```

### Principes d’architecture en production

- Kubernetes est la cible principale de production. Docker Swarm convient aux déploiements simples et aux tests de démarrage.
- Externalisez les services avec état sauf si un opérateur dédié les gère.
- Kafka `SASL_SSL`, MQTT TLS, S3 TLS, connexions privées PostgreSQL et Redis.
- Kubernetes — politiques réseau bloquantes par défaut, Pod Security `restricted`, tags immuables, sondes de disponibilité et de vie, HPA, PDB, répartition topologique.
- Injectez les secrets via un gestionnaire, External Secrets Operator ou un mécanisme externe équivalent.
- Flink gère l’état en production. Le normaliseur Rust sans état s’active explicitement.
- Les images utilisent la signature sans clé. Une règle d’admission facultative vérifie l’identité du workflow protégé.

## Organisation des fichiers

| Dossier | Contenu |
| --- | --- |
| [`.github/workflows/`](.github/workflows/) | CI, analyses, builds et contrôles de déploiement |
| [`airflow/dags/`](airflow/dags/) | DAG Airflow |
| [`apicurio/bootstrap/`](apicurio/bootstrap/) | Schémas initiaux du registre |
| [`ioarriot_contracts/`](ioarriot_contracts/) | Fonctions Python pour tester et traiter les événements |
| [`deploy/kubernetes/base/`](deploy/kubernetes/base/) | Manifestes Kubernetes de base |
| [`deploy/kubernetes/processing/`](deploy/kubernetes/processing/) | Flink ou Rust, au choix |
| [`deploy/kubernetes/overlays/production/`](deploy/kubernetes/overlays/production/) | Surcharge Kustomize de production |
| [`deploy/swarm/`](deploy/swarm/) | Piles Swarm et tests de démarrage |
| [`docs/`](docs/) | Architecture, conformité et procédures |
| [`flink/jobs/`](flink/jobs/) | Traitements de flux PyFlink |
| [`management-console/`](management-console/) | Console interne |
| [`mqtt-kafka-bridge/`](mqtt-kafka-bridge/) | Passerelle Rust de MQTT vers Kafka |
| [`stream-normalizer/`](stream-normalizer/) | Normaliseur Rust léger entre topics Kafka |
| [`ioarriot-event-contracts/`](ioarriot-event-contracts/) | Contrats et validateurs Rust partagés |
| [`wildfi-decoder-runner/`](wildfi-decoder-runner/) | Lanceur Rust du décodeur Java WildFi |
| [`pipelines/`](pipelines/) | Rejeu et reprise d’historique |
| [`scripts/`](scripts/) | Initialisation et tests de démarrage |
| [`tests/`](tests/) | Tests unitaires, d’intégration et de déploiement |
| [`wildfi-decoder/`](wildfi-decoder/) | Image du décodeur binaire hors ligne |

## Topics des événements

| Topic | Rôle |
| --- | --- |
| `raw.sensor` | Télémétrie et mesures WildFi décodées |
| `raw.gps` | GPS / GNSS |
| `raw.image2d.meta`, `raw.image3d.meta` | Métadonnées des images 2D et 3D |
| `raw.video2d.meta`, `raw.video3d.meta` | Métadonnées des vidéos 2D et 3D |
| `media.object.events` | Notifications du stockage objet |
| `features.events` | Caractéristiques calculées |
| `state.latest` | Dernier état après compactage |
| `dlq.events` | Événements invalides ou sans route |

Topics de gouvernance, sécurité, résilience et conformité (Data Act, DGA) — [`docker-compose.yml`](docker-compose.yml), [`apicurio/bootstrap/`](apicurio/bootstrap/), [procédure](docs/runbooks/security-resilience-compliance.md).

Topics et identités de production indépendants du fournisseur — [`deploy/kafka/topics.yaml`](deploy/kafka/topics.yaml).

## Développement local

### Prérequis

- Docker Engine + Compose v2
- Python 3.12+ (`uv`) — tests locaux et outils reproductibles
- Rust — contrôle natif de la passerelle MQTT-Kafka
- `kubectl` — générer les manifestes Kubernetes

### Configurer les secrets locaux

Travaillez dans `components/IoARRIoT`. Copiez le modèle seulement si `.env` est absent.

```bash
test -f .env || cp .env.example .env
mkdir -p secrets
```

Complétez les fichiers indiqués dans les procédures et `.env.example`. Ne versionnez jamais les secrets. Les exclusions sont définies dans `.gitignore`, `.dockerignore` (`.env`, `secrets/`).

### Démarrer la pile de développement

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml up -d --build
```

Pour traiter les flux Kafka sans état, choisissez le profil du normaliseur Rust comme alternative à la tâche PyFlink minimale. Réservez l’exécution simultanée sur `features.events` et `state.latest` à une comparaison volontaire.

```bash
docker compose --profile rust-normalizer -f docker-compose.yml up -d --build stream-normalizer
```

| Service | Adresse de développement |
|---|---|
| Airflow | `http://localhost:8088` |
| Flink | `http://localhost:8081` |
| Apicurio Registry | `http://localhost:8082/apis/registry/v3` |
| Management Console | `http://localhost:8090` |
| Grafana | `http://localhost:3000` |
| Prometheus | `http://localhost:9090` |
| RustFS S3 | `http://127.0.0.1:9000` |
| RustFS Console | `http://127.0.0.1:9001` |

### Stockage objet local

Dans `.env`, attribuez des valeurs distinctes à `RUSTFS_ACCESS_KEY` et `RUSTFS_SECRET_KEY` en exécutant deux fois `openssl rand -hex 16`. Compose monte les clés comme secrets pour RustFS, l’initialisation des compartiments et Flink. Airflow et Beam les lisent dans les variables du SDK AWS.

Quatre nœuds RustFS possèdent chacun leur volume Docker sur un même hôte. HAProxy distribue les requêtes S3 par chemin aux nœuds sains. En développement, l’API et la première console écoutent sur la boucle locale. Kubernetes et Swarm utilisent un S3 externe.

- S3 — `http://rustfs:9000` (`us-east-1`)
- Caddy — `https://storage.<STORAGE_BASE_DOMAIN>` (ECDSA P-384 pour les nouveaux certificats)
- Prometheus → HAProxy — `rustfs:8405/metrics`
- **RustFS S3 Storage** — disponibilité des nœuds et trafic S3

`rustfs-init` crée six compartiments de médias versionnés ainsi que `flink-checkpoints`, `flink-savepoints`.

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml up -d --wait rustfs
docker compose -f docker-compose.yml -f docker-compose.dev.yml run --rm --no-deps rustfs-init
```

`bash scripts/smoke-rustfs.sh` vérifie l’initialisation et récupère deux versions d’un objet dans un projet Compose isolé, supprimé ensuite.

### Cluster de bases de données local

Les trois nœuds Patroni utilisent PostgreSQL 19.0 + PostGIS 3.7. TimescaleDB 2.33.0-dev — [commit de main épinglé](https://github.com/timescale/timescaledb/commit/dc8715d7935b10f9dd552bc48757a0d93b2113e6).

Cette version de développement est utilisée en attendant la prise en charge officielle de PostgreSQL 19. Le Dockerfile vérifie l’empreinte SHA-256 de l’archive source. Mettez à jour le commit et l’empreinte ensemble.

Debezium publie `public` et `_timescaledb_internal`. Il capture les tables applicatives de `public` puis diffuse les écritures des fragments vers `appdb.public.<hypertable>`. Debezium 3.6.4 interroge des colonnes supprimées dans TimescaleDB 2.29. L’image Connect locale recompile donc le lecteur pour `timescaledb_information.chunks`.

```bash
docker compose up -d --build --wait haproxy
docker compose exec -T pg1 patronictl -c /home/postgres/postgres.yml list
docker compose exec -T pg1 psql -U postgres -d appdb -c 'SELECT version()' -c '\dx'
```

### Flink

Après modification des dépendances, lancez `docker compose build flink-jobmanager`. L’image inclut PyFlink 2.2.2, le connecteur Kafka, un sérialiseur JVM pour les clés d’entité et les valeurs JSON de `state.latest` et l’exporteur Prometheus. Activez uniquement le système de fichiers S3 dans `ENABLE_BUILT_IN_PLUGINS`.

### Test de bout en bout

```bash
bash scripts/smoke-e2e.sh
```

Le test démarre les services essentiels, soumet la tâche Flink minimale, publie des exemples MQTT, vérifie les topics Kafka et les artefacts Apicurio et collecte les diagnostics en cas d’échec.

## Déploiement en production

### Kubernetes

[`deploy/kubernetes/overlays/production`](deploy/kubernetes/overlays/production/)

1. Remplacez chaque tag `sha-REPLACE_WITH_RELEASE_SHA` par un tag SHA immuable de la version.
2. Remplacez les adresses d’exemple dans `runtime-config.production.example.env`.
3. Fournissez `ioarriot-secrets` via un gestionnaire de secrets ou External Secrets Operator.
4. Limitez `ipBlock` des NetworkPolicies aux CIDR privés des dépendances réelles.
5. Vérifiez la présence de metrics-server ou d’un autre fournisseur de métriques HPA.

```bash
kubectl kustomize deploy/kubernetes/overlays/production >/tmp/ioarriot-production.yaml
```

Après génération locale, appliquez les manifestes via GitOps ou la chaîne de déploiement une fois toutes les valeurs d’exemple remplacées.

### Docker Swarm

[`deploy/swarm/ioarriot-stack.yml`](deploy/swarm/ioarriot-stack.yml) utilise des services externes (Kafka, MQTT, S3, PostgreSQL, Redis). Créez d’abord les [secrets Swarm](deploy/swarm/README.md).

```bash
docker stack config -c deploy/swarm/ioarriot-stack.yml
docker stack deploy -c deploy/swarm/ioarriot-stack.yml ioarriot
```

## Sécurité d’exécution

- Kafka `SASL_SSL` + SCRAM, MQTT TLS (port par défaut `8883`).
- Exigez un jeton Bearer dans la console pour `/api/*` et chaque écriture.
- Appliquez Pod Security `restricted` aux espaces de production et de test CI. Refusez le trafic réseau par défaut.
- Rejetez les tags modifiables et valeurs d’exemple en CI. Fixez ressources et sondes, retirez les capacités Linux et désactivez le montage automatique des jetons de service.

### Livraison et doublons

La livraison est garantie au moins une fois. La passerelle Rust acquitte MQTT QoS 1 après confirmation de Kafka. Le normaliseur valide les offsets source après acquittement des deux enregistrements dérivés. Les producteurs Kafka idempotents évitent les doublons lors des reprises internes. Les consommateurs doivent gérer une panne entre livraison en aval et acquittement de la source.

Fournissez un identifiant source stable (`event_id`, `message_id`, `measurement_id`, `sequence`, `counter`).

La passerelle en déduit par hachage un identifiant de 64 caractères stable lors d’un rejeu. À défaut, chaque livraison reçoit un nouvel identifiant. Des doublons restent possibles, mais les mesures distinctes de même valeur sont préservées.

### `/metrics`

La passerelle expose la disponibilité, les livraisons MQTT, les transferts durables, les rejets en DLQ, les erreurs de boucle et la latence des acquittements Kafka. La disponibilité exige un SUBACK accordant QoS 1 à chaque abonnement et une vérification réussie des métadonnées Kafka. Un refus par ACL ou un QoS réduit fait échouer la boucle.

- Kafka — contrôle toutes les 15 s, délai maximal de 5 s même sans trafic.
- Entrée en file ≤ 5 s · livraison au courtier ≤ 30 s.
- `received_total` compte les rejeux et repart à zéro au redémarrage. Le rapport des compteurs ne mesure pas les événements uniques sur 30 jours.
- IoARR Kubernetes — `PodMonitor` · [Limites de mesure](../../docs/slo.md).

## Tests et contrôles qualité

```bash
uv run python -m unittest discover -s tests/unit -p "test_*.py" -v
cargo fmt --check --all
cargo clippy --workspace --locked -- -D warnings
cargo test --workspace --locked
uv run python -m unittest -v tests/integration/test_platform_integration.py
uv run --with PyYAML python -m unittest -v tests/deployment/test_deployment_readiness.py
uv run python -m unittest -v tests/test_application_smoke.py
```

Les workflows du composant couvrent aussi les contrôles suivants.

- Pre-commit — YAML, JSON, Ruff, Mypy, djLint.
- CodeQL, Bandit, OSSAR, OSV Scanner, SonarQube, envoi de la couverture à Codacy.
- Construction des images avec SBOM et attestations de provenance.
- Génération Kubernetes et simulation côté serveur, génération et tests Swarm, déploiement de la passerelle dans kind.

## Exploitation et procédures

- [Exploitation](docs/runbooks/operations.md)
- [Sauvegarde et restauration](docs/runbooks/backup-restore.md)
- [Durcissement](docs/runbooks/security-hardening.md)
- [Sécurité, résilience et conformité](docs/runbooks/security-resilience-compliance.md)
- [Ingestion WildFi](docs/runbooks/wildfi-ingestion.md)
- [Règlement sur la gouvernance des données](docs/runbooks/data-governance-act.md)
- [Règlement sur les données](docs/runbooks/data-act.md)
- [Catalogue des jeux de données et plan de gestion](docs/runbooks/data-management-plan.md)
- [Export vers Zenodo](docs/runbooks/zenodo-export.md)
- [Export vers OpenAIRE](docs/runbooks/openaire-export.md)

Le [wiki versionné](docs/wiki/) décrit l’architecture de production, le déploiement, la configuration, les procédures, la mise à l’échelle et les contrôles de sécurité.

## Prise en charge de WildFi

- MQTT — `$share/ingestors/wildfi/#`
- GPS / GNSS → `raw.gps`
- IMU, environnement, proximité, mouvement, métadonnées → `raw.sensor`
- `wildfi-decoder` — décodage binaire hors ligne avec un lanceur Rust et une version épinglée du décodeur Java.

[WildFi](docs/runbooks/wildfi-ingestion.md) · [`wildfi-decoder-config.yaml`](deploy/kubernetes/overlays/production/wildfi-decoder-config.yaml) · [`wildfi-decoder-job.yaml`](deploy/kubernetes/overlays/production/wildfi-decoder-job.yaml)

## Contribuer

Avant toute demande de fusion, consultez [CONTRIBUTING.md](CONTRIBUTING.md).

[Accueil des contributeurs](docs/community/contributor-onboarding.md) · [Guide de la communauté de développement](docs/community/developer-community-playbook.md) · [Gouvernance de la communauté](docs/community/community-governance.md)

1. Accompagnez les modifications de tests et exécutez les contrôles ci-dessus.
2. Si le déploiement change, générez les manifestes Kubernetes et Swarm sans valeurs d’exemple en production.
3. Mettez à jour le README, le wiki, les procédures et les guides pour tout changement visible. Faites un commit ciblé et poussez-le sur GitHub.

[Code de conduite](CODE_OF_CONDUCT.md) · [Signaler un problème de sécurité en privé](SECURITY.md)

## Licence

[LICENSE](LICENSE)
