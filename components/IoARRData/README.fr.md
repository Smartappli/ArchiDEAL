# IoARRData

[English](README.md) · **Français** · [Deutsch](README.de.md) · [Nederlands](README.nl.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![GitHub Pages](https://img.shields.io/badge/docs-IoARR-006451)](https://smartappli.github.io/IoARR/)

[IoARR](../../README.fr.md) · [Manuel](https://smartappli.github.io/IoARR/fr/) · [TP interactifs](https://smartappli.github.io/IoARR/lab.html#fr/30-replay)

Où chercher une mesure manquante ? Le type de donnée vous indique quel service interroger. IoARRData regroupe trois services Django indépendants. Sous Docker, chacun dispose de sa propre base PostgreSQL. Le tableau indique le port local à utiliser pour chaque service.

| Couche | Port local | PostgreSQL | Données |
| --- | ---: | --- | --- |
| `core_layer` | `7000` | `core-db` | Projets, membres, objets observés et expériences |
| `gps_layer` | `7001` | `gps-db` | Capteurs GPS, relevés bruts, positions traitées et événements WildFi (`raw.gps`) |
| `sensor_layer` | `7002` | `sensor-db` | Capteurs génériques, mesures et événements WildFi (`raw.sensor`) |

## Architecture

GPS et Sensor référencent les objets observés par l’UUID `observed_object_id` géré par Core, sans clé étrangère entre bases. [IoARRHost](../IoARRHost/README.fr.md) publie les routes via APISIX.

Envoyez les événements WildFi par HTTP à `/api/ingest/wildfi/...` ou consommez directement le JSON d’[IoARRIoT](../IoARRIoT/README.fr.md) avec la commande Django `consume_ioarriot_kafka`. Les deux voies utilisent la même logique d’ingestion idempotente.

| Kafka | Processus | Modèle Django |
| --- | --- | --- |
| `raw.gps` | `gps-ioarriot-consumer` | `gps_data.GPSFix` |
| `raw.sensor` | `sensor-ioarriot-consumer` | `sensor_data.DecodedSensorEvent` |

Les deux tables conservent le contenu décodé, les métadonnées de transport et les champs suivants.

- IoARRIoT — `device_id`, `timestamp`, `source`, `mqtt_topic`, `ingested_at`
- Idempotence — `event_id`, `payload_hash`

## Prérequis

- Python `>=3.14`
- Docker Engine + Docker Compose (PostgreSQL local)
- PowerShell

## Installation locale

Exécutez les commandes depuis `components/IoARRData`.

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r core_layer\requirements.txt
.\.venv\Scripts\python.exe -m pip install -r gps_layer\requirements.txt
.\.venv\Scripts\python.exe -m pip install -r sensor_layer\requirements.txt
.\.venv\Scripts\python.exe -m pip install pytest pytest-django pytest-cov
```

[`pyproject.toml`](pyproject.toml) répertorie aussi les versions cibles. L’installation en mode éditable nécessite de configurer explicitement le paquetage des trois couches.

## Vérifications locales

Avec les dépendances dans `.venv`, lancez le script pour compiler le code, vérifier Django, détecter les migrations manquantes et exécuter les tests. La seconde commande limite ces contrôles à GPS.

```powershell
.\scripts\validate.ps1
```

```powershell
.\scripts\validate.ps1 -Layer gps
```

Contrôles manuels pour les trois couches

```powershell
.\.venv\Scripts\python.exe -m compileall -q core_layer gps_layer sensor_layer
cd core_layer; ..\.venv\Scripts\python.exe manage.py check; ..\.venv\Scripts\python.exe -m pytest . --ds=core.settings -q
cd ..\gps_layer; ..\.venv\Scripts\python.exe manage.py check; ..\.venv\Scripts\python.exe -m pytest . --ds=gps.settings -q
cd ..\sensor_layer; ..\.venv\Scripts\python.exe manage.py check; ..\.venv\Scripts\python.exe -m pytest . --ds=sensor.settings -q
cd ..
```

Appliquez les migrations et créez un administrateur local pour Core. Adaptez le dossier et les paramètres pour `gps_layer` ou `sensor_layer`.

```powershell
cd core_layer
..\.venv\Scripts\python.exe manage.py migrate
..\.venv\Scripts\python.exe manage.py createsuperuser
cd ..
```

## Exécution avec PostgreSQL

Si `.env` n’existe pas, copiez le modèle.

```powershell
Copy-Item .env.example .env
```

Renseignez les clés Django, les mots de passe PostgreSQL et `IOARRDATA_INGEST_TOKEN` avant le démarrage.

```powershell
docker compose up --build
```

### Santé et supervision

- `GET http://localhost:7000/health/live/`
- `GET http://localhost:7000/health/ready/`
- `GET http://localhost:7000/metrics/`
- `GET http://localhost:7001/health/live/`
- `GET http://localhost:7001/health/ready/`
- `GET http://localhost:7001/metrics/`
- `GET http://localhost:7002/health/live/`
- `GET http://localhost:7002/health/ready/`
- `GET http://localhost:7002/metrics/`

### Administration des données scientifiques

- `GET/POST http://localhost:7000/api/experiments/` · `GET/PATCH/DELETE http://localhost:7000/api/experiments/{uuid}/`
  Reliez une expérience à un projet Core et à des objets observés existants.
- `GET/POST http://localhost:7002/api/sensors/` · `GET/PATCH/DELETE http://localhost:7002/api/sensors/{uuid}/`
  Métadonnées des capteurs génériques (`code`, `vendor`, `model`).
- `GET/POST http://localhost:7001/api/gps-sensors/` · `GET/PATCH/DELETE http://localhost:7001/api/gps-sensors/{uuid}/`
  Métadonnées des capteurs GPS (`code`, date d’achat, fréquence, fournisseur, modèle, carte SIM et état actif).

Ces routes exigent le statut staff Django en développement ou le groupe administrateur OIDC en production. Supprimer un capteur lié à des mesures, positions ou objets observés renvoie `409 Conflict`. Aucune donnée scientifique n’est supprimée en cascade.

### WildFi

- `GET http://localhost:7001/api/wildfi/gps/`
- `POST http://localhost:7001/api/ingest/wildfi/gps/`
- `POST http://localhost:7001/api/ingest/wildfi/gps/batch/`
- `GET http://localhost:7002/api/wildfi/sensor/`
- `POST http://localhost:7002/api/ingest/wildfi/sensor/`
- `POST http://localhost:7002/api/ingest/wildfi/sensor/batch/`

Définissez `IOARRDATA_INGEST_TOKEN` sous Docker local. Transmettez ce jeton dans `X-IOARRDATA-INGEST-TOKEN` pour l’ingestion uniquement. Il ne donne aucun droit de lecture ni d’administration.

L’administration et les listes WildFi acceptent une session DRF ou Basic pour le personnel local. L’introspection OIDC vérifie l’activité du jeton Bearer, l’émetteur, l’audience, le sujet stable et le groupe administrateur sans créer d’utilisateur persistant. Fournissez les identifiants client via un gestionnaire de secrets.

- `IOARRDATA_OIDC_INTROSPECTION_URL`, `IOARRDATA_OIDC_ISSUER`, `IOARRDATA_OIDC_AUDIENCE`
- `IOARRDATA_OIDC_CLIENT_ID`, `IOARRDATA_OIDC_CLIENT_SECRET`
- `IOARRDATA_OIDC_GROUPS_CLAIM`, `IOARRDATA_OIDC_READ_GROUPS`, `IOARRDATA_OIDC_ADMIN_GROUPS`, `IOARRDATA_OIDC_TIMEOUT_SECONDS`

Les groupes de lecture et d’administration doivent être non vides et distincts. La lecture seule ne suffit pas pour les routes scientifiques. Toute configuration OIDC absente ou incohérente bloque les requêtes Bearer.

### Kafka

Démarrez les deux consommateurs avec le profil IoARRIoT.

```powershell
docker compose --profile ioarriot up --build
```

- `IOARRDATA_KAFKA_BOOTSTRAP_SERVERS` — valeur par défaut `kafka1:9092,kafka2:9092,kafka3:9092`.
- `IOARRDATA_KAFKA_SECURITY_PROTOCOL=SASL_SSL` — Pour un cluster sécurisé, renseignez les identifiants SASL et chemins des certificats comme dans [`.env.example`](.env.example). Valeurs de repli — IoARRIoT `KAFKA_*`.

Sur Kubernetes, chaque processus expose le port interne `9100`.

- `/healthz` — processus uniquement.
- `/readyz` — interrogation Kafka récente et réussie, base accessible.
- `/metrics` — résultats, erreurs de lecture, de validation des offsets et de base, histogrammes de durée d’écriture et d’âge à la première insertion. Seules étiquettes — `service`, `result`.
- Réglages — `IOARRDATA_CONSUMER_METRICS_PORT`, `IOARRDATA_CONSUMER_STALE_AFTER_SECONDS`, `IOARRDATA_CONSUMER_DATABASE_CHECK_INTERVAL_SECONDS`.

Un réplica sans partition peut rester prêt pendant une mise à jour progressive. L’alerte de capacité utilise `ioarrdata_consumer_kafka_assigned` pour détecter l’absence de partition sur l’ensemble des réplicas.

## Contrats d’ingestion

### `raw.gps`

```json
{
  "event_id": "gps-event-1",
  "device_id": "wildfi-17",
  "timestamp": "2026-05-24T12:30:00Z",
  "source": "wildfi-mqtt",
  "mqtt_topic": "wildfi/wildfi-17/gps",
  "latitude": 50.6333,
  "longitude": 5.5667,
  "altitude_m": 121.5,
  "speed_m_s": 1.8,
  "heading_deg": 84.5,
  "payload": {
    "fix": 3,
    "hdop": 0.9
  }
}
```

### `raw.sensor`

```json
{
  "event_id": "sensor-event-1",
  "device_id": "wildfi-17",
  "timestamp": "2026-05-24T12:30:00Z",
  "source": "wildfi-mqtt",
  "mqtt_topic": "wildfi/wildfi-17/sensor",
  "payload": {
    "sensor_type": "temperature",
    "value": 18.5,
    "unit": "C"
  }
}
```

Les routes de traitement par lots acceptent un tableau JSON ou `{"events": [...]}`.

| IoARRIoT | Colonnes de stockage |
| --- | --- |
| `altitude_m`, `speed_m_s`, `heading_deg` | `altitude`, `speed`, `heading` |
| Alias acceptés | `alt`, `course`, `lat`, `lon`, `lng` |

Pour `raw.sensor`, IoARRData détermine `sensor_type` dans cet ordre.

1. `sensor_type` (premier niveau)
2. `payload.sensor_type`
3. `payload.type`
4. Suffixe connu de `mqtt_topic` (`imu`, `environment`, `proximity`, `movement`, `metadata`, …)
5. Déduction à partir des clés du contenu

| HTTP | Signification |
| --- | --- |
| `201 Created` | Événement inséré |
| `200 OK` | Événement connu ou lot traité |
| `400 Bad Request` | Contenu invalide. `detail` indique le champ en cause si possible. |
| `403 Forbidden` | Jeton d’ingestion invalide |

Le couple `source` + `event_id` empêche les doublons. Sans identifiant, le service calcule un `payload_hash` stable à partir du contenu de l’événement.

Le contrôle préalable de production vérifie pour chaque topic `min.insync.replicas >= 2` et `unclean.leader.election.enable=false`. Limitez le compte Kafka du Job à la lecture des métadonnées et aux droits `Describe`, `DescribeConfigs`. N’accordez aucun droit de production ou de modification de topic.

## Lecture des événements

Le personnel peut filtrer par appareil et intervalle de temps. [IoARRInterface](../IoARRInterface/README.fr.md) demande les 20 derniers résultats avec `summary=true`.

```powershell
Invoke-RestMethod "http://localhost:7001/api/wildfi/gps/?device_id=wildfi-17&from=2026-05-24T12:00:00Z&to=2026-05-24T13:00:00Z&limit=20&summary=true"
Invoke-RestMethod "http://localhost:7002/api/wildfi/sensor/?device_id=wildfi-17&sensor_type=temperature&from=2026-05-24T12:00:00Z&to=2026-05-24T13:00:00Z&limit=20&summary=true"
```

- GPS — `id`, `device_id`, `observed_object_id`, `timestamp`, `latitude`, `longitude`
- Sensor — `id`, `device_id`, `observed_object_id`, `timestamp`, `sensor_type`

Le serveur exclut du résumé le champ `payload`, les métadonnées de transport et tous les autres détails. Omettez `summary=true` pour lire le détail avec les mêmes droits.

## Limites de la gestion

Les API gèrent les associations d’expériences et les métadonnées des capteurs. Cartes, import ou acquisition en masse, routage et rétention restent indisponibles. Les listes d’accès d’IoARRInterface règlent uniquement la visibilité du catalogue IoARRHost. Elles ne fournissent ni stockage IoARRData ni droits par ligne sur les événements GPS et Sensor.

## Profil Compose durci

Utilisez ce profil en local ou en préproduction. Déployez la production complète depuis `deploy/kubernetes/` à la [racine d’IoARR](../../docs/deployment.md). Pour tester Kafka, injectez les variables de `.env.example` depuis le gestionnaire de secrets dans le processus Compose avant le démarrage.

```powershell
docker compose -f docker-compose.yml -f docker-compose.prod.yml --profile ioarriot up --build
```

### Variables obligatoires

- `CORE_DJANGO_SECRET_KEY`, `GPS_DJANGO_SECRET_KEY`, `SENSOR_DJANGO_SECRET_KEY`
- `CORE_DJANGO_ALLOWED_HOSTS`, `GPS_DJANGO_ALLOWED_HOSTS`, `SENSOR_DJANGO_ALLOWED_HOSTS`
- `CORE_DATABASE_HOST`, `GPS_DATABASE_HOST`, `SENSOR_DATABASE_HOST`
- `CORE_DATABASE_USER`, `GPS_DATABASE_USER`, `SENSOR_DATABASE_USER`
- `CORE_DATABASE_PASSWORD`, `GPS_DATABASE_PASSWORD`, `SENSOR_DATABASE_PASSWORD`
- `DATABASE_SSLMODE=verify-full`, `DATABASE_SSLROOTCERT_SOURCE` (chemin de la CA PostgreSQL)
- `IOARRDATA_INGEST_TOKEN` (GPS, Sensor)
- `IOARRDATA_KAFKA_BOOTSTRAP_SERVERS`, `IOARRDATA_KAFKA_SASL_USERNAME`, `IOARRDATA_KAFKA_SASL_PASSWORD`, `IOARRDATA_KAFKA_SSL_CAFILE_SOURCE`

Les conteneurs lancent `python manage.py check --deploy` avant les migrations. Ils exigent HTTPS, HSTS, le contrôle du certificat et du nom d’hôte PostgreSQL et un jeton d’ingestion pour GPS et Sensor. `docker-compose.prod.yml` monte les certificats des deux CA en lecture seule sous `/run/secrets` et impose `SASL_SSL`, la vérification du nom d’hôte Kafka et des identifiants SASL non vides. Ne placez jamais les mots de passe de production dans `.env` ou Git.

### Variables facultatives et valeurs par défaut

- `CORE_DATABASE_NAME`, `GPS_DATABASE_NAME`, `SENSOR_DATABASE_NAME`
- `IOARRDATA_KAFKA_AUTO_OFFSET_RESET`, `IOARRDATA_KAFKA_MAX_RECORDS`, `IOARRDATA_KAFKA_POLL_TIMEOUT_MS`
- `IOARRDATA_KAFKA_SASL_MECHANISM` → `SCRAM-SHA-512`
- `IOARRDATA_KAFKA_SSL_CERTFILE`, `IOARRDATA_KAFKA_SSL_KEYFILE` (identité TLS cliente facultative hors Compose standard)
- `IOARRDATA_GPS_KAFKA_TOPIC`, `IOARRDATA_GPS_KAFKA_GROUP_ID`, `IOARRDATA_SENSOR_KAFKA_TOPIC`, `IOARRDATA_SENSOR_KAFKA_GROUP_ID`
- `SENTRY_DSN`, `SENTRY_ENVIRONMENT`, `SENTRY_TRACES_SAMPLE_RATE`, `SENTRY_SEND_DEFAULT_PII`
- `DJANGO_SECURE_SSL_REDIRECT`, `DJANGO_SECURE_HSTS_INCLUDE_SUBDOMAINS`, `DJANGO_SECURE_HSTS_PRELOAD` → `true`
- `DJANGO_SECURE_HSTS_SECONDS` → `31536000`

La production impose `DJANGO_DEBUG=false`. Le démarrage refuse les valeurs incorrectes.

- `DATABASE_CONN_MAX_AGE`, `DJANGO_SECURE_HSTS_SECONDS` — entiers positifs ou nuls.
- `SENTRY_TRACES_SAMPLE_RATE` — `0` ≤ taux ≤ `1`.

## Exploitation

- `/metrics/` — métriques compatibles avec Prometheus.
- Appliquez les migrations de chaque couche avant d’ouvrir le trafic.
- Utilisez le modèle vierge `.env.example` en local. Injectez les secrets de production sans fichier persistant.
- `docker-compose.dev.yml`, `docker-compose.staging.yml` — fichiers vides, sans surcharge.
