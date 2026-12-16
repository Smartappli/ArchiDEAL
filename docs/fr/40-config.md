# Paramètres, versions et commandes

[IoARR](README.md) · **Français** · [English](../en/40-config.md) · [Deutsch](../de/40-config.md) · [Nederlands](../nl/40-config.md) · [Español](../es/40-config.md) · [Português](../pt/40-config.md)

Avant de modifier un port ou un mot de passe, regardez quelle pile vous avez démarrée. Les quatre composants réunis lisent le fichier `.env` à la racine du dépôt. Les exercices Flink et RustFS utilisent un autre fichier dans `components/IoARRIoT`.

## A · `.env`

| Variable | Utilisation |
| --- | --- |
| `IOARR_HTTP_PORT` | Port local d’APISIX, 8080 par défaut |
| `IOARR_IMAGE_TAG` | Étiquette de compilation locale |
| `APISIX_ADMIN_KEY` | Initialisation et publication des routes |
| `VERNEMQ_DISTRIBUTED_COOKIE`, `VERNEMQ_ADMIN_PASSWORD` | Identité interne et client MQTT de test |
| `IOARRIOT_REGISTRY_DATABASE_PASSWORD` | Base dédiée au registre |
| `CORE_`, `GPS_`, `SENSOR_` | Chaque service possède ses propres `DATABASE_PASSWORD` et `DJANGO_SECRET_KEY` |
| `IOARRDATA_INGEST_TOKEN` | Écriture HTTP automatisée |
| `IOARRHOST_API_TOKENS`, `IOARRHOST_ADMIN_API_TOKENS` | Séparer les droits de service et d’administration |

## B · `components/IoARRIoT/.env`

| Variable | Rôle |
| --- | --- |
| `RUSTFS_ACCESS_KEY`, `RUSTFS_SECRET_KEY` | Deux valeurs aléatoires distinctes partagées par les clients S3 locaux |
| `MQTT_TOPICS`, `WILDFI_TOPIC_PREFIXES` | Abonnements et préfixes des appareils |
| `AIRFLOW_FERNET_KEY`, `AIRFLOW_JWT_SECRET` | Chiffrement Airflow et signature des jetons |
| `ACME_EMAIL`, `STORAGE_BASE_DOMAIN` | TLS Caddy sur `storage.<domain>` |
| `S3_ENDPOINT_URL` | Adresse interne des clients Airflow et Beam, `http://rustfs:9000` |

## Clés des certificats TLS

Les nouveaux certificats utilisent ECDSA P-384 par défaut. Sous Kubernetes, l’Ingress demande à cert-manager une clé ECDSA de 384 bits. Caddy utilise `key_type p384` pour l’accès à RustFS. Si la clé ou le certificat manque, APISIX génère son certificat de secours autosigné avec OpenSSL et la courbe `secp384r1`. Au redémarrage, il conserve la clé et le certificat existants.

## Versions vérifiables

| Pile | Logiciels | Fichier |
| --- | --- | --- |
| A | Kafka 4.4.0 · VerneMQ 2.2.1 · PostgreSQL 19.0 · Valkey 9.2.2 · NATS 2.15.3 | `compose.yaml` |
| A / C | APISIX 3.21.0 · Wolfi · SAML 0.2.7 | `deploy/apisix-runtime/Dockerfile` |
| B | RustFS 1.0.7 · HAProxy 3.4.9 · Flink 2.2.2 | `components/IoARRIoT/docker-compose.yml` |
| B | PostgreSQL 19.0 · PostGIS 3.7 · TimescaleDB 2.33.0-dev | `components/IoARRIoT/README.md` |

La version TimescaleDB est un instantané de développement épinglé par commit et empreinte. Les trois nœuds Patroni utilisent la même image. Vérifiez la compatibilité des extensions sur les données de test avant toute décision d’exploitation.

## Contrôles de contribution

Dans un environnement Linux avec les dépendances des tests et Node.js, lancez les vérifications correspondantes. `make test-interface` réinstalle les dépendances depuis le verrou npm.

```bash
python -m unittest discover -s tests -p 'test_*.py'
make test-iot
make test-interface
```

## Lancer les tests sous Windows avec PowerShell

À la racine du dépôt, ouvrez PowerShell et activez un environnement virtuel Python 3.14. Installez Git pour Windows si nécessaire. Les tests utilisent Git Bash pour vérifier les scripts et simulent les réponses de Cosign. Vous pouvez les exécuter sans cluster.

```powershell
python -m pip install PyYAML
python -m unittest discover -s tests -q
Push-Location components/IoARRIoT
try {
    python -m unittest discover -s tests/unit -q
    python -m unittest -q tests/integration/test_platform_integration.py tests/deployment/test_deployment_readiness.py tests/test_application_smoke.py
} finally {
    Pop-Location
}
```

Pour tester les services avec Docker, suivez la [première séance](10-start.md).

---

← [TP 6 · Choisir un point de reprise](35-release.md) · [IoARR](README.md) · [Sauvegarde et reprise](41-recovery.md) →
