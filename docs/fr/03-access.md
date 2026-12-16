# Accès, routes et isolation

[ArchiDEAL](README.md) · **Français** · [English](../en/03-access.md) · [Deutsch](../de/03-access.md) · [Nederlands](../nl/03-access.md) · [Español](../es/03-access.md) · [Português](../pt/03-access.md)

## Suivre un appel du navigateur

Exécutez ces blocs après l’étape 3 de la première visite, dans le terminal qui contient `base`. Comparez les routes de santé et la collection protégée.

```bash
for path in / /dealhost/api/gateway/health/ready/ /dealiot/healthz \
  /dealdata/core/health/ready/ /dealdata/gps/health/ready/ \
  /dealdata/sensor/health/ready/; do
  curl -sS -o /dev/null -w "%{http_code} $path\n" "$base$path"
done
```

```bash
curl -sS -o /dev/null -w '%{http_code}\n' "$base/dealdata/sensor/api/wildfi/sensor/"
```

Attendez six réponses `200` puis `403` dans la pile compacte. APISIX retire le préfixe du module. Par exemple, `/dealiot/healthz` devient `/healthz`. Le schéma d’origine est transmis dans `X-Forwarded-Proto`.

```bash
docker compose config --services
docker compose config --networks
docker compose port apisix 9080
```

| Réseau local | Fonction | Exemples |
| --- | --- | --- |
| `edge` | Entrée web | APISIX, DEALInterface |
| `api` | Appels internes | APISIX, DEALData |
| `event` | Transport des événements | Kafka, DEALIoT |
| `ingest` | Acquisition MQTT | VerneMQ, DEALIoT |
| `data` | Persistance | DEALData, PostgreSQL |
| `host` | Commande des modules | DEALHost, NATS, Valkey, etcd |

## Publication des routes

Le service `apisix-bootstrap` installe les routes initiales en mode traditionnel avec etcd. DEALHost peut ensuite publier des routes `module-` sans chevauchement. Même une cible identique ne permet pas de reprendre une route réservée. La révocation dynamique reste indisponible. Évitez les essais de publication irréversibles sur un environnement partagé.

[Première visite en local](10-start.md) · [Préparer une décision de mise en service](05-production.md)

---

← [Identité, validation et persistance](02-contracts.md) · [ArchiDEAL](README.md) · [Superviser du navigateur à PostgreSQL](04-operations.md) →
