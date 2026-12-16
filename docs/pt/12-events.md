# Publicar uma posição e uma temperatura

[ArchiDEAL](README.md) · [Français](../fr/12-events.md) · [English](../en/12-events.md) · [Deutsch](../de/12-events.md) · [Nederlands](../nl/12-events.md) · [Español](../es/12-events.md) · **Português**

**A · 20 min** — Inicie o ambiente compacto. Verifique o `.env` antes de o carregar. Use uma máquina privada de teste sem rastreio Bash `set -x`. O cliente MQTT local usa a palavra-passe de demonstração.

## 1. Gere dois eventos distintos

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

As mensagens partilham o dispositivo e a hora UTC. Os sufixos `-g` e `-t` distinguem os identificadores. O contentor temporário acede ao VerneMQ pela rede privada `ingest`.

```mermaid
flowchart TD
  D["Estação B17"] --> G["devices/B17/gps"]
  D --> T["devices/B17/sensor"]
  G --> K[raw.gps] --> P[(GPS)]
  T --> S[raw.sensor] --> Q[(Sensor)]
  G -.-> R["Reenvio idêntico"]
  R -.-> K
```

## 2. Verifique ambas as leituras

```bash
check_lab() {
  docker compose exec -T "dealdata-$1" python - \
    --compose-event-layer "$1" --device-id "$id" < scripts/check-architecture.py
}
check_lab gps
check_lab sensor
```

Procure `ok: persisted gps event` e `ok: persisted sensor event` com o mesmo identificador. O script verifica a rejeição anónima, consulta cada API pelo APISIX e elimina a sessão local temporária.

## 3. Repita com a mesma identidade

```bash
publish_lab gps "$gps"
check_lab gps
```

Mantenha `id`, `stamp` e `gps` intactos. A verificação deve encontrar uma posição. Repetir o primeiro passo criaria outra estação e invalidaria a comparação.

[Identidade, validação e persistência](02-contracts.md) · [Workshop · Validar uma estação de campo](20-field.md) · [Exercício 1 · Quantas medições?](30-replay.md)

---

← [Registar um dispositivo sem perder alterações](11-registry.md) · [ArchiDEAL](README.md) · [Recuperar uma versão anterior de um objeto](13-rustfs.md) →
