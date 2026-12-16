# IoARRHost

[English](README.md) · [Français](README.fr.md) · **Deutsch** · [Nederlands](README.nl.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![GitHub Pages](https://img.shields.io/badge/docs-IoARR-006451)](https://smartappli.github.io/IoARR/)

[IoARR](../../README.de.md) · [Handbuch](https://smartappli.github.io/IoARR/de/) · [Interaktive Übungen](https://smartappli.github.io/IoARR/lab.html#de/35-release)

Welche Version haben Sie veröffentlicht und welche läuft gerade? IoARRHost führt den Anwendungskatalog von [Smartappli/IoARR](../../README.de.md) und bewahrt die Metadaten jeder veröffentlichten Version auf. Der Dienst prüft die Verfügbarkeit der Anwendungen und verwaltet die Routen in Apache APISIX. Granian stellt die Django-6-Anwendung über ASGI bereit.

Eine Veröffentlichung fixiert die Image-Prüfsummen und geprüften Laufzeitprofile. Die Bereitstellung einer geprüften Version in Kubernetes erfordert einen ausdrücklichen Aufruf der Laufzeit-API. Ein Worker und ein isolierter Controller gleichen den Zustand asynchron ab. Image-Erstellung, eigene Domains und Mandantenkontingente gehören nicht zum Dienst.

## Aufgaben und Architektur

Erfassen Sie aktivierbare Module (`apps.hosting.Module`), synchronisieren Sie den Anwendungszustand mit GitHub und veröffentlichen Sie APISIX-Routen auf Anfrage oder über signierte GitHub-Webhooks.

```mermaid
flowchart TD
  GitHub["Smartappli/IoARR"] -->|webhook / API| App["Django 6 ASGI + Granian"]
  App --> Hosting["apps.hosting"]
  App --> Gateway["apps.gateway"]
  App --> Valkey["Valkey"]
  Gateway -->|Admin API| APISIX["Apache APISIX"]
  APISIX --> Services["Nachgelagerte Dienste"]
  Hosting --> Queue[("Auftragswarteschlange")]
  Queue --> Worker["process_runtime_operations"]
  Worker -->|TLS| Controller["runtime-controller"]
  Controller --> Kubernetes
```

| Verzeichnis | Aufgabe |
| --- | --- |
| [`ioarrhost/settings/`](ioarrhost/settings/) | Einstellungen (`base`, `dev`, `prod`, `env`) |
| [`apps/hosting/`](apps/hosting/) | Katalog und REST-API für Module, Anwendungen, Versionen und Datensätze |
| [`apps/gateway/`](apps/gateway/) | Integration und Orchestrierung von GitHub und APISIX |
| [`infra/apisix/`](infra/apisix/) | Beispiel für APISIX im Standalone-Modus |

## Wichtige Endpunkte

### Zustand und Gateway

- `GET /api/gateway/health/live/` — nur lokaler Prozess, keine externen Abhängigkeiten.
- `GET /api/gateway/health/ready/` — PostgreSQL + Valkey. `503` bei Ausfall eines Dienstes.
- `GET /api/gateway/health/` — Kompatibilitätsalias für die Bereitschaftsprüfung.
- `POST /api/gateway/github/sync/` — letzten Commit eines zugelassenen Repositorys abrufen. Der Name muss der Konfiguration entsprechen. GitHub erhält den Branch als Abfrageparameter.
- `GET /api/gateway/github/repositories/` — Repositorys, erlaubte Ereignisse, zugeordnete Module und öffentliche Routen.
- `POST /api/gateway/github/webhook/` — signierte Routenveröffentlichung. Pflichtheader — `X-Hub-Signature-256`, `X-GitHub-Event`, `X-GitHub-Delivery`. Jede Zustellung wird innerhalb von 24 Stunden höchstens einmal verarbeitet.

### Vorschau und Veröffentlichung von APISIX-Routen

`POST /api/gateway/apisix/publish/`

1. `dry_run=true` — prüfen Sie die Vorschau ohne Aufruf der APISIX-Admin-API. Antworttext und Kopfzeile `ETag` enthalten dasselbe deterministische starke ETag.
2. `dry_run=false` — senden Sie genau dieses ETag in `If-Match`. APISIX erhält die geprüften Daten.

| HTTP | Grund |
| --- | --- |
| `428` | Fehlende Vorbedingung |
| `400` | Ungültiges ETag |
| `412` | Inhalt seit der Vorschau geändert |
| `409` · `code=module_disabled` | Modul in der Datenbank deaktiviert. Auch die Vorschau ist gesperrt. Kein Rückgriff auf das Manifest. |
| `400` · `code=module_unknown` | Slug fehlt in Datenbank und Manifesten |
| `409` · `code=module_not_production_ready` | Produktion erfordert ein geprüftes Manifest mit `production_ready=true` |

Produktionsrouten übernehmen die Überwachungsplugins. Nur IoARRHost, IoARRIoT und die drei IoARRData-Schichten erhalten das OIDC-Token in `Authorization` und prüfen es per Introspektion. Andere Ziele entfernen `Authorization` und `X-Forwarded-Access-Token`. Die Entwicklungsumgebung behält den eingehenden Autorisierungsheader und aktiviert OpenTelemetry nur mit lokalem Collector.

Vor Vorschau und Veröffentlichung verwirft IoARRHost mehrdeutige oder kodierte Pfade sowie identische, über- oder untergeordnete Pfade von Bootstrap-Routen und anderen aktiven Modulen. Nur Bootstrap darf seine Routen erstellen oder ersetzen, selbst bei gleichem Slug, Pfad und Ziel. Folgende Präfixe sind reserviert.

`/oauth2` · `/healthz` · `/readyz` · `/apisix` · `/ioarrhost` · `/ioarriot` · `/ioarrdata`

### Katalog und Verwaltung

- `GET/POST /api/hosting/modules/` — gehostete Module verwalten.
- `GET/POST /api/hosting/tools/` — Werkzeuge mit mehreren möglichen Modulen.
- `GET/POST /api/hosting/applications/` — Anwendungen mit mehreren Modulen, unabhängig von der Bereitstellung.
- `POST /api/hosting/autodiscover/` — Module, Werkzeuge und Anwendungen aus Manifesten erkennen.
- `GET /hosting/manage/` — Module, Werkzeuge, sichtbare Datensätze, Anwendungen und Erkennung verwalten.
- `POST /i18n/setlang/` — Oberflächensprache ändern.

### Kubernetes-Bereitstellungen

- `GET /api/hosting/runtime-environments/` — zugelassene Umgebungen und Funktionen.
- `GET/POST /api/hosting/deployments/` — Soll- und Istzustand, asynchrones Anlegen. Filter — `application_id`, `environment`, `observed_state`, `active=true|false`. [IoARRInterface](../IoARRInterface/README.de.md) liest alle Seiten mit aktiven Einträgen, damit gelöschte Einträge keine verwaltbaren Bereitstellungen verdecken.
- `GET/PATCH/DELETE /api/hosting/deployments/{uuid}/` — lesen, bedingt konfigurieren oder mit starkem ETag entfernen.
- `POST /api/hosting/deployments/{uuid}/actions/` — `start`, `stop`, `restart`, `scale` (je nach Umgebung).
- `GET /api/hosting/deployments/{uuid}/operations/` · `GET /api/hosting/operations/{uuid}/` — dauerhafter Verlauf. Aktive Vorgänge stehen zur Wiederaufnahme nach dem Neuladen an erster Stelle.
- `POST /api/hosting/deployments/{uuid}/log-requests/` — je Bereitstellung ein begrenzter temporärer Protokollauszug einer Komponente zur selben Zeit. Aktionen, Änderungen und Entfernen bleiben möglich.

### Datensätze und Identitätsverwaltung

- `GET/POST /api/hosting/datasets/` — Katalog und Sichtbarkeitslisten.
- `GET /api/hosting/dataset-principals/` · APISIX `GET /ioarrhost/api/hosting/dataset-principals/` — Verzeichnis für Personal zur ACL-Pflege. Enthält Kennungen, Bezeichnungen, nötige E-Mail-Adressen, Status, Identitätstypen, Gruppennamen und ein eigenes Kennzeichen für die OIDC-Bereitstellung. Keine Claims, Berechtigungslisten oder Token.
- `GET/POST /api/iam/users/` — Benutzer, Gruppen, Berechtigungen und `set-password`.
- `GET/POST /api/iam/oidc-identities/` — technische OIDC-Identitäten für ACLs auflisten und einrichten, nur für Superuser.
- `GET/POST /api/iam/groups/` — Gruppen, Rollen und Berechtigungen.
- `GET /api/iam/permissions/` — Django-Berechtigungskatalog.
- `GET /iam/manage/` — IAM-Verwaltungskonsole.

## Client-SDKs für Werkzeuge und Anwendungen

Führen Sie die Beispiele in `components/IoARRHost` aus. `YOUR_TOKEN` ist ein Platzhalter. Halten Sie lokale Zugangsdaten aus Git heraus.

### R · [`sdk/r/ioarrhostR`](sdk/r/ioarrhostR/)

- `ioarrhost_client(base_url, token)`
- `create_tool(...)`, `update_tool(...)`, `list_tools(...)`
- `create_application(...)`, `update_application(...)`, `list_applications(...)`

```r
# install.packages(c("httr2", "jsonlite"))
source("sdk/r/ioarrhostR/R/client.R")

client <- ioarrhost_client("http://localhost:8000", token = "YOUR_TOKEN")

create_tool(
  client,
  name = "Backoffice",
  slug = "backoffice",
  description = "Administration",
  module_ids = c(1, 2),
  enabled = TRUE
)

create_application(
  client,
  name = "Storefront",
  slug = "storefront",
  description = "E-commerce",
  module_ids = c(1),
  enabled = TRUE
)
```

### Python · [`sdk/python`](sdk/python/)

```python
from ioarrhost_sdk import IoARRHostClient

client = IoARRHostClient("http://localhost:8000", token="YOUR_TOKEN")

client.create_tool(
    name="Backoffice",
    slug="backoffice",
    description="Administration",
    module_ids=[1, 2],
    enabled=True,
)

client.create_application(
    name="Storefront",
    slug="storefront",
    description="E-commerce",
    module_ids=[1],
    enabled=True,
)
```

### Rust · [`sdk/rust/ioarrhost-sdk`](sdk/rust/ioarrhost-sdk/)

```rust
use ioarrhost_sdk::IoARRHostClient;

fn demo() -> Result<(), reqwest::Error> {
    let client = IoARRHostClient::new("http://localhost:8000", Some("YOUR_TOKEN".to_string()));

    client.create_tool("Backoffice", "backoffice", "Administration", vec![1, 2], true)?;
    client.create_application("Storefront", "storefront", "E-commerce", vec![1], true)?;
    Ok(())
}
```

### Go · [`sdk/go/ioarrhost-sdk`](sdk/go/ioarrhost-sdk/)

```go
package main

import (
    "fmt"

    ioarrhostsdk "github.com/Smartappli/IoARR/components/IoARRHost/sdk/go/ioarrhost-sdk"
)

func main() {
    client := ioarrhostsdk.NewClient("http://localhost:8000", "YOUR_TOKEN")
    resp, err := client.CreateTool("Backoffice", "backoffice", "Administration", []int{1, 2}, true)
    if err != nil {
        panic(err)
    }
    fmt.Println(string(resp))
}
```

### Julia · [`sdk/julia/IoARRHostSDK.jl`](sdk/julia/IoARRHostSDK.jl/)

```julia
using IoARRHostSDK

client = IoARRHostClient("http://localhost:8000"; token="YOUR_TOKEN")
create_tool(client; name="Backoffice", slug="backoffice", description="Administration", module_ids=[1, 2], enabled=true)
```

### Java · [`sdk/java/ioarrhost-sdk`](sdk/java/ioarrhost-sdk/)

```java
import io.ioarrhost.sdk.IoARRHostClient;
import java.util.List;

IoARRHostClient client = new IoARRHostClient("http://localhost:8000", "YOUR_TOKEN");
String response = client.createTool("Backoffice", "backoffice", "Administration", List.of(1, 2), true);
System.out.println(response);
```

## Hosting- und Gateway-Manifeste

| Quelle | Erforderlich | Optional |
| --- | --- | --- |
| `manifests/modules/*.json` | `name`, `slug`, `image` | `branch`, `repository_owner`, `repository_name`, `source_path`, `deployment_target`, `public_path`, `upstream_host`, `upstream_port`, `healthcheck_path`, `contract_topics`, `production_ready`, `enabled` |
| `manifests/tools/*.json`, `manifests/applications/*.json` | `name`, `slug` | `description`, `enabled`, `module_slugs`, `version` (SemVer), `version_notes` |

Repository-Manifeste ([`manifests/repositories/*.json`](manifests/repositories/))

- `repository_full_name`, `allowed_events`
- `source_dependency` (`type`, `repository_full_name`, `versioning`, `version`, `ref`, `commit_sha`)
- `path_mappings` (`prefix`, `module_slug`)
- `route_defaults` (`module_slug`, `public_path`, `upstream_host`, `upstream_port`)

Die Erkennung erstellt oder aktualisiert `Module`, `Tool` und `HostedApplication`, synchronisiert Verknüpfungen und speichert bei vorhandenem Feld `version` eine unveränderliche Version. Nur Änderungen an Metadaten, Verknüpfungen oder aktueller Version erhöhen die Revision. Identische Eingaben bleiben wirkungslos. Abweichende Hinweise zur gleichen Version machen die Erkennung rückgängig.

Repository-Manifeste ordnen GitHub-Webhooks den Modulen zu und definieren APISIX-Standardrouten ohne Datenbankeinträge anzulegen. Jeder `source_path` in `Smartappli/IoARR` benötigt einen passenden Eintrag in `path_mappings`.

### Sprachen der Verwaltungsoberfläche

`/hosting/manage/` — Die Sprachauswahl bietet Arabisch, vereinfachtes Chinesisch, Englisch, Französisch, Russisch und Spanisch.

[`locale/<lang>/LC_MESSAGES/django.po`](locale/)

## Versionen von Werkzeugen und Anwendungen

`Tool` / `HostedApplication` — aktuelle Version (`current_version`), Veröffentlichungsdatum (`released_at`), Verlauf (`versions`). Filter — `?current_version=<semver>`.

- `GET /api/hosting/tools/{id}/versions/`
- `POST /api/hosting/tools/{id}/versions/` — `{ "version": "1.2.3", "notes": "...", "source": "manual" }`
- `GET /api/hosting/applications/{id}/versions/`
- `POST /api/hosting/applications/{id}/versions/` — `If-Match` (aktuelles starkes ETag der Anwendung).

| HTTP | Ergebnis der Veröffentlichung |
| --- | --- |
| `201` | Neue Version. Nur die Veröffentlichung aktualisiert die beiden schreibgeschützten Katalogfelder. |
| `200` | Gleiche Nummer, `notes` und `source`. Die vorhandene Version wird zurückgegeben. Datum, Revision und Katalogverweis bleiben gleich. Es entsteht kein Ereignis. |
| `409` · `code=version_conflict` | Andere Metadaten für dieselbe Nummer. Keine Änderung. |

Verlauf, per Digest gesicherter Laufzeitstand, Katalogverweis und Erhöhung von `HostedApplication.revision` bilden eine atomare Änderung. Dieselbe Zeilensperre schützt `If-Match`. Erfolgsantworten enthalten das aktuelle ETag, auch bei identischer Wiederholung mit aktueller Revision. Alle Images und Profile müssen für die Bereitstellung geeignet sein.

## Kubernetes-Laufzeit

Die Laufzeit-API liefert `503`, bis `IOARRHOST_RUNTIME_ENABLED=true` gesetzt ist. Der Webserver prüft Profile und speichert Vorgänge dauerhaft ohne Kubernetes-Zugangsdaten. Ein separater Worker übernimmt einen Auftrag befristet und ruft den internen Controller über TLS mit Bearer-Token auf. Wählen Sie Dauerbetrieb oder einen einzelnen Durchlauf.

```bash
python manage.py process_runtime_operations
python manage.py process_runtime_operations --once
```

| Worker-Endpunkt | Prüfung |
| --- | --- |
| `/health/ready` | Aktueller Schleifendurchlauf und Zugriff auf die Warteschlangendatenbank |
| `/health/live` | Fehler nach zwei Heartbeat-Zeitlimits, damit Kubernetes einen blockierten Worker neu startet |
| `/metrics` | Länge und Alter der Warteschlange nach Status, Vorgangstypen, abgelaufene Leases und aktive Controllerfehler |

Der Worker nutzt eine eigene Schnittstelle. Metriklabels enthalten keine Anwendungs-, Bereitstellungs- oder Idempotenz-IDs. Der Controller prüft über `/metrics` mit TLS den Kubernetes-Zugriff. Die NetworkPolicy lässt nur Prometheus zu.

### Ablauf eines Vorgangs

Jede Änderung benötigt einen `Idempotency-Key` mit 8 bis 128 zulässigen Zeichen. Verwenden Sie beim Anlegen das ETag der `HostedApplication`, für Konfiguration, Aktionen, Protokollanfragen und Löschung das der Bereitstellung. `202` bedeutet eingereiht. Das Ergebnis steht im Vorgang.

Jedes bei der Veröffentlichung erfasste Modul muss diese Bedingungen erfüllen.

1. Aktiviert, Kubernetes als Ziel und laufzeitkompatibler Slug.
2. Durch die Umgebungsrichtlinie erlaubtes unveränderliches Image (`repository@sha256:<64 hex>`).
3. Aktives, geprüftes Profil mit exakt passendem Digest für Port, Probe, Ressourcen, Konfigurationsschlüssel und Netzwerkregeln.

Die Umgebung begrenzt Protokollauszüge. Der Cache löscht sie nach fünf Minuten. Antworten tragen `Cache-Control: private, no-store`. Eigene Domains erfordern eine gemeinsame Transaktion für DNS, Zertifikate und OIDC-Callbacks. Der Controller lehnt Domains und FQDNs in `network_egress` ab, bis die Netzwerkregeln durchsetzbar sind.

Nach Entfernung aller Deployments, Services, HPAs und ConfigMaps der Komponenten löscht der Controller seine Zustands-ConfigMap. Ein erneutes `DELETE` ohne Zustand erzeugt nur vorübergehende Daten zur Bereinigung. Bei neuen Bereitstellungen werden alte Einträge mit `phase=deleted` entfernt, um das Namespace-Kontingent zu schonen.

### Controller- und Worker-Einstellungen

```bash
IOARRHOST_RUNTIME_ENABLED=true
IOARRHOST_RUNTIME_CONTROLLER_URL=https://runtime-controller.internal
IOARRHOST_RUNTIME_CONTROLLER_TOKEN=<secret>
IOARRHOST_RUNTIME_CONTROLLER_TIMEOUT_SECONDS=15
IOARRHOST_RUNTIME_CONTROLLER_CA_FILE=/var/run/runtime-controller-ca/ca.crt
IOARRHOST_RUNTIME_WORKER_METRICS_BIND=127.0.0.1
IOARRHOST_RUNTIME_WORKER_METRICS_PORT=9102
IOARRHOST_RUNTIME_WORKER_HEARTBEAT_TIMEOUT_SECONDS=90
```

In Produktion teilt der Webserver nur den Aktivierungsschalter mit dem Worker. Der Worker bindet Controller-Token und CA-Bündel ein. Nur der Controller-Pod hat Kubernetes-Rechte im isolierten Anwendungs-Namespace.

Ein Kubernetes-`Lease` serialisiert `deploy`, `action` und `undeploy` je Bereitstellung. Der Controller erneuert die Sperre während der Änderung, übernimmt verwaiste Sperren erst nach Ablauf und gibt sie unter Kubernetes-Vorbedingungen frei. Status und Protokolle lassen sich ohne Sperre lesen.

- `RUNTIME_CONTROLLER_LEASE_DURATION_SECONDS` — 30 s
- `RUNTIME_CONTROLLER_LEASE_ACQUIRE_TIMEOUT_SECONDS` — 10 s → `429 runtime_busy` (Worker versucht es erneut)

### Verweise auf Geheimnisse

Vertrauliche Werte sind in `configuration` verboten. In `secret_refs` sind nur kanonische Namen aus `RuntimeEnvironment.policy.allowed_secret_refs` zulässig. Der Controller bildet daraus `<RUNTIME_CONTROLLER_SECRET_NAME_PREFIX>-<name>`. Nehmen Sie `ioarrapp-` niemals in einen Verweis auf.

Der Controller darf keine Secrets lesen. Er hat nur `get` auf die Betreiber-ConfigMap `ioarrhost-runtime-secret-catalog` in einem anderen Namespace. Vor Änderungen muss jeder JSON-Eintrag den aufgelösten Namen und die erlaubten Umgebungsschlüssel ohne Geheimwerte enthalten. Ein leerer Katalog oder fehlende oder falsche Einträge blockieren die Änderung. Kubernetes meldet fehlende Secrets oder Schlüssel beim Rollout ohne Werte offenzulegen.

Legen Sie die Secrets an, ersetzen Sie den unveränderlichen Katalog und synchronisieren Sie die logischen Namen mit der Umgebung.

```bash
python manage.py provision_runtime_environment \
  --allowed-secret-ref database \
  --allowed-secret-ref shared-api
```

- Ohne Optionen — mit leerer Liste beginnen oder bestehende Liste behalten.
- `--allowed-secret-ref` — gesamte Liste ersetzen.
- `--clear-allowed-secret-refs` — Liste ausdrücklich leeren.

## Werkzeuge und Anwendungen verwalten

### Modulfilter

- `?enabled=true|false`
- `?repository=Smartappli/IoARR` · `?repository=IoARR`
- `?repository_owner=Smartappli` · `?repository_name=IoARR`
- `?deployment_target=compose|kubernetes|swarm|external`
- `?has_public_route=true|false`

### Filter für Werkzeuge und Anwendungen

- `?enabled=true|false`
- `?module_slug=<slug>`
- `?search=<text>` — Name, Slug, Beschreibung, Modul-Slug

### Modulverknüpfungen

- `POST /api/hosting/tools/{id}/attach-module/` → `{ "module_id": <id> }`
- `POST /api/hosting/tools/{id}/detach-module/` → `{ "module_id": <id> }`
- `GET /api/hosting/tools/{id}/modules/`
- `POST /api/hosting/applications/{id}/attach-module/` → `{ "module_id": <id> }`
- `POST /api/hosting/applications/{id}/detach-module/` → `{ "module_id": <id> }`
- `GET /api/hosting/applications/{id}/modules/`

Jede `HostedApplication` hat eine positive schreibgeschützte `revision` und ein starkes ETag wie `"3"` in der Detailantwort. Senden Sie diesen Wert bei Änderungen, Veröffentlichungen und Modulverknüpfungen in `If-Match`. Änderungen erhöhen die Revision und lösen bei aktivem Core NATS einen Benachrichtigungsversuch aus. Wiederholte Zuordnungen oder Trennungen bleiben wirkungslos.

`PATCH` · `PUT` · `DELETE` · `attach-module` · `detach-module` · Veröffentlichung

- `428` — fehlender Header
- `400` — schwaches oder fehlerhaftes ETag
- `412` — veraltete Revision, aktuelles ETag in der Antwort

## Lokaler Start

Kopieren Sie in `components/IoARRHost` bei Bedarf die Vorlage, ersetzen Sie die Platzhalter und starten Sie Compose.

```bash
test -f .env || cp .env.example .env
```

```bash
docker compose up
```

- Granian ASGI — [http://localhost:8000](http://localhost:8000). Beim Start laufen `migrate` + `collectstatic`.
- SQLite — `IOARRHOST_DB_PATH` (`/data/db.sqlite3`).
- `valkey` — Zustandsprüfung und persistentes Volume.
- APISIX wartet auf die Betriebsbereitschaft der Django-API, bevor es Routen freigibt.

## Sicherheit und Produktion

- Ersetzen Sie alle Platzhalter einschließlich `replace-me`. Geben Sie extern nur APISIX frei.
- `DJANGO_ALLOWED_HOSTS` — leere Werte und `*` verhindern den Start.
- `IOARRHOST_API_TOKENS` — Lesezugriffe der Dienstkonten. `IOARRHOST_ADMIN_API_TOKENS` — Verwaltung.
- OIDC — `IOARRHOST_OIDC_INTROSPECTION_URL`, `IOARRHOST_OIDC_ISSUER`, `IOARRHOST_OIDC_AUDIENCE`, `IOARRHOST_OIDC_READ_GROUPS`, `IOARRHOST_OIDC_ADMIN_GROUPS` und vertrauliche Client-Zugangsdaten.

Die Introspektion prüft Tokenaktivität, Aussteller, Zielgruppe und Mitgliedschaft vor der Authentifizierung. Nur der oberste Claim aus `IOARRHOST_OIDC_GROUPS_CLAIM` (Standard `groups`) gewährt Gruppenrechte. Die folgenden Claims gewähren keine Rechte. Direkte dauerhafte ACLs erfordern eine separate Einrichtung.

`scope` · `scp` · `roles` · `realm_access.roles`

### APISIX

- `APISIX_ROUTE_ALLOWED_UPSTREAM_HOSTS` und/oder `APISIX_ROUTE_ALLOWED_UPSTREAM_SUFFIXES`
- `APISIX_ROUTE_ALLOWED_UPSTREAM_PORTS`
- `APISIX_ROUTE_ALLOWED_UPSTREAMS` — exakte Paare `host:port`

Zulässig sind nur DNS-Namen innerhalb der erlaubten Domänengrenzen, erlaubte Ports und explizite Paare. Das verhindert die freie Kombination von Host und Port. IP-Adressen, `localhost` und Metazeichen sind verboten. Ohne Richtlinie bleibt die dynamische Veröffentlichung in Produktion gesperrt. In der Entwicklung liefern Manifeste und `APISIX_UPSTREAM_HOST` die Vorgaben. `APISIX_ROUTE_RESERVED_PATH_PREFIXES` ergänzt die festen Präfixe.

**`409` · `code=route_revocation_unavailable`**

IoARRHost behandelt jedes `Module` mit vollständigem Routing-Tripel als möglicherweise veröffentlicht. Deaktivieren, Löschen, Umbenennen und Änderungen an Pfad oder Ziel sind gesperrt. Andere Metadaten bleiben editierbar. Module ohne öffentliche Route sind löschbar. Externes Entfernen hebt die Sperre nicht auf. Die Rücknahme erfordert ein autorisiertes APISIX-`DELETE` mit Vorbedingung und dauerhaftem Audit-Eintrag. Direkte Admin-API-Eingriffe umgehen diesen Schutz und erfordern ein separates Verfahren.

### Webhooks, Datenbank und Abhängigkeiten

- GitHub — `GITHUB_WEBHOOK_SECRET`, `GITHUB_ALLOWED_REPOSITORIES=Smartappli/IoARR`, `X-GitHub-Delivery` (Deduplizierung für 24 Stunden).
- Produktion erfordert PostgreSQL und lehnt SQLite ab — `IOARRHOST_DATABASE_SSLMODE=verify-full`, `IOARRHOST_DATABASE_SSLROOTCERT`.
- Das Image installiert `requirements.lock` mit `--require-hashes`. Exportieren Sie die Datei nach Aktualisierungen aus `uv.lock`.

```bash
uv export --frozen --no-dev --no-emit-project --format requirements.txt --output-file requirements.lock
```

## ASGI, Cache und Sitzungen

- Nur ASGI, kein WSGI-Einstiegspunkt — `ioarrhost.asgi:application`.
- `granian --interface asgi ioarrhost.asgi:application`
- `SESSION_ENGINE=django.contrib.sessions.backends.cached_db` — Datenbankpersistenz und Valkey-Cache.
- `CACHES["default"]` → `VALKEY_URL`. Nur isolierte Entwicklung — `redis://valkey:6379/1`. Produktion erfordert TLS (`rediss://<host>:6380/1`).
- Statische Dateien — `ServeStatic` + `CompressedManifestStaticFilesStorage`.

## Interne Nachrichten (NATS)

| Variable | Standardwert |
| --- | --- |
| `NATS_URL` | `nats://nats:4222` |
| `NATS_STREAM` | `ioarrhost` |
| `NATS_SUBJECT_PREFIX` | `ioarrhost` |
| `NATS_ENABLED` | `false` |

Ereignisthemen zwischen Diensten

- `ioarrhost.hosting.module.created`
- `ioarrhost.hosting.tool.version-released`
- `ioarrhost.gateway.route.publish.requested`

Consumer — `python -m apps.common.events.worker`.

## GitHub-Workflows

Im Monorepo läuft [Component CI](../../.github/workflows/components.yml). Die folgenden Definitionen unter `.github/workflows/` in der Komponente beschreiben die eigenständigen Prüfungen.

- [CI Django IoARRHost](.github/workflows/ci.yml) — Linux, macOS, Windows · Python 3.12–3.14 · Migrationsprüfung, Tests, Abdeckung und Kompilierung (`coverage.xml`).
- [SonarCloud](.github/workflows/sonarcloud.yml) — Ubuntu, Python 3.14, `SonarSource/sonarqube-scan-action`, [`sonar-project.properties`](sonar-project.properties).
- [Validate APISIX Routes](.github/workflows/apisix-routes-validate.yml) — JSON sowie Kern-, IoARRIoT- und IoARRData-Routen prüfen.
- [Validate Hosting Manifests](.github/workflows/hosting-manifests-validate.yml) — Manifeste, APISIX-Routen und Renovate-Scans abgleichen, strenge Image-Tags für `production_ready=true`.
- [Pre-commit](.github/workflows/pre-commit.yml) — `uv run pre-commit run --all-files --show-diff-on-failure` (Ruff `--select ALL`, `ruff-format`).

Die folgenden Befehle laufen auf einem isolierten CI-Runner. Die Option `--system` installiert die Pakete in dessen Python-Umgebung.

```bash
uv pip install --system -r requirements.txt
uv pip install --system -e .
uv pip install --system coverage
uv run python manage.py makemigrations --check --dry-run
DJANGO_SETTINGS_MODULE=ioarrhost.settings.test uv run coverage run manage.py test tests --verbosity 2
uv run coverage report --fail-under=80
uv run coverage xml -o coverage.xml
```

### Automatische Abhängigkeitspflege

- [Dependabot](.github/dependabot.yml) — wöchentlich (Python, Rust, Go, Docker Compose, GitHub Actions). `runtime-risk` — pip im Stammverzeichnis, Compose und Actions.
- [Renovate](.github/workflows/renovate.yml) — reguläre Ausdrücke erkennen Docker-Images in `manifests/modules/*.json` (`smartappli-ghcr`, `public-image`). Genehmigen Sie Hauptversionen im Dependency Dashboard. Bevorzugen Sie für Berechtigungen und Auslöser `secrets.RENOVATE_TOKEN` gegenüber dem Ersatz `github.token`.
- [`manifests/repositories/ioarr.json`](manifests/repositories/ioarr.json) — fixiert den Quellstand über die Git-Commit-SHA.
- Implizite Tags, `latest` und `local-placeholder` erfordern `production_ready=false`. Verwenden Sie in Produktion ein explizites Versions-Tag oder einen Digest.

## Sichtbarkeit von Datensätzen

Melden Sie sich unter `/hosting/manage/` an. Einträge müssen aktiv (`enabled=true`) und direkt (`dataset.users`) oder über eine Gruppe (`dataset.groups`) zugewiesen sein. Superuser sehen alle aktiven Einträge. Die API beschränkt Konten ohne Staff-Status ebenso. Das Personal sieht alle Einträge und darf den Katalog bearbeiten.

- Filter — `enabled`, `module_slug`, `search`, `ordering`.
- Nur Personal — `user_id`, `group_id`, ACL `user_ids`, `group_ids`.
- Schreibzugriffe erfordern Staff-Status oder ein gleichwertiges Admin-Token.

Die Listen regeln nur die Sichtbarkeit im Katalog. [IoARRData](../IoARRData/README.de.md) prüft seine eigene Administratorgruppe für GPS- und Sensor-Ereignisse dienstweit, unabhängig von Datensätzen, beobachteten Objekten und Zeilen.

### Stabile OIDC-Identität einrichten

Direkte ACLs verwenden einen stabilen lokalen Schlüssel aus `issuer + sub`. Der veränderliche `preferred_username` wird ignoriert. Der Claim `groups` kann bestehenden Django-Gruppen entsprechen. Ein statisches Diensttoken behält seinen technischen `username` und sieht ohne passende lokale Identität oder Gruppe keine Einträge.

Nach `python manage.py migrate` kann ein Superuser oder ein Admin-Token aus `IOARRHOST_ADMIN_API_TOKENS` diese Anfrage ohne Geheimwerte senden.

`POST /api/iam/oidc-identities/`

```json
{
  "issuer": "https://identity.example.com/realms/ioarr",
  "subject": "248289761001",
  "display_name": "Ada Operator",
  "email": "ada@example.com"
}
```

Der Wert `issuer` muss genau `IOARRHOST_OIDC_ISSUER` entsprechen. Verwenden Sie kanonisches HTTPS mit Schema und Host in Kleinbuchstaben, ohne Zugangsdaten, Abfrage, Fragment, Punktsegmente oder expliziten Port 443. Fehlende, ungültige oder abweichende Einstellungen ergeben `400`. Das Subjekt darf weder leer sein noch Leerraum am Rand enthalten.

Die API berechnet `oidc:<sha256(issuer + NUL + sub)>` und verbindet den Schlüssel mit einem technischen Django-`User` ohne Staff- oder Superuser-Rechte und ohne nutzbares Passwort. Zusätzliche Felder wie berechneter Schlüssel, Passwörter und OIDC-Token werden abgelehnt.

- `201` — `created=true`, `user_id`, `acl_username`.
- `200` — `created=false`. Nur `display_name` und `email` dürfen sich ändern. Prüfen Sie `metadata_updated`.
- `409` — belegter lokaler Schlüssel oder inkonsistente Verknüpfung.
- `GET /api/iam/oidc-identities/` — Identitäten und lesbare Bezeichnungen (`Cache-Control: no-store`).

Fügen Sie die erhaltene `user_id` bei einem Datensatz-`PATCH` mit aktuellem ETag in `If-Match` zu `user_ids` hinzu. `GET /api/iam/users/` enthält ein lesbares, optionales `oidc_identity`. Die Benutzer-API liefert `409` beim Ändern von Name oder Rechten, Setzen eines Passworts oder Löschen dieses technischen Kontos.

`oidc_identity` → `display_name`, `email`, `issuer`, `subject`, `label`.

### OIDC-Identität entfernen

`DELETE /api/iam/oidc-identities/{id}/` · `Cache-Control: no-store`

Nur Superuser dürfen die Anfrage ohne Nachrichtentext senden. Die API sperrt Identität und Benutzer. Eine direkte Datensatz-ACL, Gruppe, Berechtigung oder ungültige Zuordnung zum erwarteten passwortlosen Konto ohne Privilegien blockiert die Löschung mit `409`. Andernfalls löscht die API beide Einträge atomar (`204`). Eine Wiederholung ergibt `404`.

`iam.oidc_acl_identity.deprovisioned` enthält nur lokale IDs, den opaken ACL-Schlüssel und den Akteur. Der ursprüngliche `subject`-Wert wird nie übertragen.

### Datenrevisionen und Audit

Die Detailansicht enthält `revision`, `updated_at` und ein starkes ETag. Senden Sie es in `If-Match` bei `PATCH`, `PUT` und `DELETE`. IoARRInterface fragt vor dem Löschen nach. Fehlende, ungültige und veraltete Tags liefern jeweils `428`, `400` und `412`. Bei veralteten Tags enthält die Antwort das aktuelle ETag und die Revision. Nur ein exakter Treffer löscht den Eintrag (`204`).

Bei aktivem Core NATS wird beim Anlegen, Ändern und Löschen versucht, `hosting.dataset.*` mit Akteur und Revision zu senden. Die Kubernetes-Basis setzt `NATS_ENABLED=false`. Diese Entwicklungsmeldungen haben weder transaktionalen Postausgang noch dauerhafte Bestätigung. Die [Produktionsfreigabe](../../docs/production-readiness.md) erfordert dauerhafte Auditprotokolle mit Akteur, Anfrage und Wiederherstellungsnachweis.
