# Registar um dispositivo sem perder alterações

[IoARR](README.md) · [Français](../fr/11-registry.md) · [English](../en/11-registry.md) · [Deutsch](../de/11-registry.md) · [Nederlands](../nl/11-registry.md) · [Español](../es/11-registry.md) · **Português**

**A · 15 min** — Abre a ficha da B17 para lhe mudar o nome. Enquanto escreve, uma colega ativa a estação. O que acontece quando guarda a alteração? Assuma os dois papéis no mesmo terminal e tenha à mão a revisão inicial.

```mermaid
sequenceDiagram
    participant A as Operador A
    participant R as Registo
    participant B as Operador B
    A->>R: POST B17
    R-->>A: 201 ETag "1"
    B->>R: GET B17
    R-->>B: 200 ETag "1"
    A->>R: PATCH If-Match "1"
    R-->>A: 200 ETag "2"
    B->>R: PATCH If-Match "1"
    R-->>B: 412 device_revision_conflict
```

## 1. Crie uma ficha de teste

```bash
set -a
source .env
set +a
base="http://127.0.0.1:$IOARR_HTTP_PORT"
collection="$base/ioarriot/api/devices"
id="b17-reg-$(date +%s)"
url="$collection/$id"
body=$(printf '{"device_id":"%s","display_name":"B17","kind":"sensor","status":"provisioning","labels":{"purpose":"lab"}}' "$id")
curl -si -H 'Content-Type: application/json' -d "$body" "$collection"
```

Confirme `201`, o campo `revision` e o cabeçalho `ETag`. Mantenha as aspas. Se o identificador já existir, repita com outro dispositivo fictício.

## 2. Reproduza e resolva o conflito

```bash
update_lab() {
  curl -si -X PATCH -H 'Content-Type: application/json' \
    -H "If-Match: $1" -d "$2" "$url"
}
update_lab '"1"' '{"status":"active"}'
update_lab '"1"' '{"display_name":"B18"}'
curl -si "$url"
```

A segunda escrita deve devolver `412`. O nome continua a ser B17 e o estado é `active`. Volte a ler a ficha e compare as alterações. Neste exercício descarte a mudança de nome.

## 3. Retire a estação de teste

```bash
curl -si -X DELETE -H 'If-Match: "2"' "$url"
curl -si "$url"
```

Espere `204` e uma terceira revisão, depois `404` ao voltar a ler. Repita o ciclo com outro identificador através da verificação do repositório.

```bash
set -a
source .env
set +a
device="lab-reg-$(date +%s)"
python scripts/check-device-registry.py --device-id "$device"
```

---

← [Primeira sessão local](10-start.md) · [IoARR](README.md) · [Publicar uma posição e uma temperatura](12-events.md) →
