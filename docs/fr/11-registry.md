# Enregistrer un appareil sans écraser une modification

[IoARR](README.md) · **Français** · [English](../en/11-registry.md) · [Deutsch](../de/11-registry.md) · [Nederlands](../nl/11-registry.md) · [Español](../es/11-registry.md) · [Português](../pt/11-registry.md)

**A · 15 min** — Vous ouvrez la fiche de B17 pour la renommer. Pendant que vous écrivez, une collègue active la station. Que se passe-t-il quand vous enregistrez ? Jouez les deux rôles dans le même terminal en gardant la révision initiale sous la main.

```mermaid
sequenceDiagram
    participant A as Opérateur A
    participant R as Registre
    participant B as Opérateur B
    A->>R: POST B17
    R-->>A: 201 ETag "1"
    B->>R: GET B17
    R-->>B: 200 ETag "1"
    A->>R: PATCH If-Match "1"
    R-->>A: 200 ETag "2"
    B->>R: PATCH If-Match "1"
    R-->>B: 412 device_revision_conflict
```

## 1. Créer une fiche jetable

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

Vérifiez `201`, le champ `revision` et l’en-tête `ETag`. Conservez les guillemets. Si l’identifiant existe déjà, choisissez-en un autre et recommencez avec un appareil fictif.

## 2. Provoquer puis résoudre le conflit

```bash
update_lab() {
  curl -si -X PATCH -H 'Content-Type: application/json' \
    -H "If-Match: $1" -d "$2" "$url"
}
update_lab '"1"' '{"status":"active"}'
update_lab '"1"' '{"display_name":"B18"}'
curl -si "$url"
```

La seconde écriture doit échouer avec `412`. Le nom reste B17 et l’état vaut `active`. Relisez la fiche, comparez les changements et décidez si le renommage reste pertinent. Ici, abandonnez-le.

## 3. Retirer la station de test

```bash
curl -si -X DELETE -H 'If-Match: "2"' "$url"
curl -si "$url"
```

Attendez `204` et une troisième révision, puis `404` lors de la relecture. Pour répéter automatiquement le cycle avec un autre identifiant, utilisez le contrôle du dépôt.

```bash
set -a
source .env
set +a
device="lab-reg-$(date +%s)"
python scripts/check-device-registry.py --device-id "$device"
```

---

← [Première visite en local](10-start.md) · [IoARR](README.md) · [Publier une position et une température](12-events.md) →
