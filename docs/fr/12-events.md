# Publier une position et une température

[IoARR](README.md) · **Français** · [English](../en/12-events.md) · [Deutsch](../de/12-events.md) · [Nederlands](../nl/12-events.md) · [Español](../es/12-events.md) · [Português](../pt/12-events.md)

**A · 20 min** — Envoyez une position GPS et une température, puis renvoyez la même position. Vous interrogerez les deux API pour savoir ce qui a été enregistré.

Démarrez la pile compacte sur une machine de test privée. Vérifiez le contenu de `.env` avant de le charger. Le client MQTT utilise le mot de passe de démonstration. Laissez le traçage Bash (`set -x`) désactivé.

## 1. Produire deux événements distincts

```bash
set -a
source .env
set +a
id="b17-$(date +%s)"
stamp=$(date -u +%Y-%m-%dT%H:%M:%SZ)
gps=$(printf '{"message_id":"%s-g","timestamp":"%s","latitude":50.8503,"longitude":4.3517}' "$id" "$stamp")
sensor=$(printf '{"message_id":"%s-t","timestamp":"%s","sensor_type":"temperature","value":21.5,"unit":"celsius"}' "$id" "$stamp")
publish_lab() {
  docker compose --profile tools run --rm --no-deps -T mqtt-client \
    -h vernemq -p 1883 -u admin -P "$VERNEMQ_ADMIN_PASSWORD" \
    -q 1 -t "devices/$id/$1" -m "$2"
}
publish_lab gps "$gps"
publish_lab sensor "$sensor"
```

Les deux messages partagent un appareil et une heure UTC. Les suffixes `-g` et `-t` distinguent leurs identifiants. Le conteneur temporaire atteint VerneMQ par le réseau privé `ingest`.

```mermaid
flowchart TD
  D["Station B17"] --> G["devices/B17/gps"]
  D --> T["devices/B17/sensor"]
  G --> K[raw.gps] --> P[(GPS)]
  T --> S[raw.sensor] --> Q[(Sensor)]
  G -.-> R["Rejeu identique"]
  R -.-> K
```

## 2. Vérifier les lectures

```bash
check_lab() {
  docker compose exec -T "ioarrdata-$1" python - \
    --compose-event-layer "$1" --device-id "$id" < scripts/check-architecture.py
}
check_lab gps
check_lab sensor
```

Dans le même terminal, cherchez `ok: persisted gps event` et `ok: persisted sensor event` avec le même identifiant. Le script teste le refus anonyme puis lit chaque API via APISIX avec une session locale temporaire qu’il supprime ensuite.

## 3. Rejouer sans changer l’identité

```bash
publish_lab gps "$gps"
check_lab gps
```

Gardez `id`, `stamp` et `gps` intacts. Le contrôle doit retrouver une seule position. Réexécuter la première étape créerait une nouvelle station et invaliderait la comparaison.

[Identité, validation et persistance](02-contracts.md) · [Atelier · Réception d’une station de terrain](20-field.md) · [TP 1 · Combien de relevés ?](30-replay.md)

---

← [Enregistrer un appareil sans écraser une modification](11-registry.md) · [IoARR](README.md) · [Retrouver la version précédente d’un objet](13-rustfs.md) →
