# IoARRInterface

[English](README.md) · [Français](README.fr.md) · **Deutsch** · [Nederlands](README.nl.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![GitHub Pages](https://img.shields.io/badge/docs-IoARR-006451)](https://smartappli.github.io/IoARR/)

[IoARR](../../README.de.md) · [Handbuch](https://smartappli.github.io/IoARR/de/) · [Interaktive Übungen](https://smartappli.github.io/IoARR/lab.html#de/31-revisions)

In IoARRInterface können Sie eine Station suchen, eine Bereitstellung verfolgen oder einen Datensatz aufrufen. Die Konsole sendet jede Anfrage an das Modul, das die Daten verwaltet. Die folgende Liste zeigt, welche API für welche Aufgabe zuständig ist.

- [IoARRHost](../IoARRHost/README.de.md) — Anwendungskatalog, unveränderliche Versionsmetadaten, asynchroner Zustandsabgleich in Kubernetes, APISIX-Routen und Zustandsprüfungen.
- [IoARRIoT](../IoARRIoT/README.de.md) — Geräte, Telemetrie und Verarbeitung vor Ort.
- [IoARRData](../IoARRData/README.de.md) — Datenerfassung, Katalogisierung und Datenherkunft.
- [IoARRInterface](../../docs/de/06-interface.md) — Navigation zwischen den von den APIs bereitgestellten Funktionen.

## Technik

Die Konsole nutzt Vite, React und TypeScript. Ein zentrales Stylesheet passt die Darstellung an die Bildschirmgröße an.

## Lokale Entwicklung

Führen Sie die folgenden Befehle in `components/IoARRInterface` aus.

```bash
npm install
npm run dev
```

Öffnen Sie [http://127.0.0.1:5173](http://127.0.0.1:5173).

## Tests und kontinuierliche Integration

```bash
npm run typecheck
npm run test:unit
npm run test:integration
npm run test:coverage
npm run build
```

Die Unit-Tests prüfen die Verbindungsproben, den API-Client für dieselbe Herkunft, Anmeldefehler und die einheitliche Behandlung von API-Fehlern. Integrationstests zeigen die React-Konsole mit kontrollierten Antworten der drei Dienste an. Sie prüfen Navigation, Lese- und Schreibzugriffe, ohne dem Browsercode Bearer-Token zugänglich zu machen.

Starten Sie nach dem Build den Vorschauserver auf Port `4173`.

```bash
npm run preview -- --host 127.0.0.1
```

Aktivieren Sie in einem zweiten Terminal Ihre virtuelle Python-Umgebung und führen Sie Selenium aus. GitHub Actions prüft Typen, Tests und Build bei Pull Requests und bei Pushes auf `main`.

```bash
python -m pip install -r requirements-e2e.txt
npm run test:selenium
```

## Lokale Moduldienste

Richten Sie jedes Modul gemäß seiner README-Datei ein. Führen Sie die Befehlspaare jeweils in einem eigenen PowerShell-Fenster unter `components/IoARRInterface` aus. Fällt eine API aus, bleibt die Konsole verfügbar und zeigt die zugehörige Verbindung als offline an.

```powershell
Set-Location ../IoARRHost
docker compose up

Set-Location ../IoARRIoT
docker compose -f docker-compose.yml -f docker-compose.dev.yml up management-console

Set-Location ../IoARRData
docker compose up core gps sensor
```

## API-Konfiguration

Der Vite-Entwicklungsserver leitet diese Pfade standardmäßig weiter.

```text
/ioarrhost       -> http://127.0.0.1:8000
/ioarriot        -> http://127.0.0.1:8090
/ioarrdata/core  -> http://127.0.0.1:7000
/ioarrdata/gps   -> http://127.0.0.1:7001
/ioarrdata/sensor -> http://127.0.0.1:7002
```

Legen Sie `.env.local` nur an, wenn die Dienste anderswo laufen.

```bash
VITE_IOARRHOST_API_URL=/ioarrhost
VITE_IOARRIOT_API_URL=/ioarriot
VITE_IOARRDATA_API_URL=/ioarrdata/core
VITE_IOARRDATA_CORE_API_URL=/ioarrdata/core
VITE_IOARRDATA_GPS_API_URL=/ioarrdata/gps
VITE_IOARRDATA_SENSOR_API_URL=/ioarrdata/sensor

IOARRHOST_PROXY_TARGET=http://127.0.0.1:8000
IOARRIOT_PROXY_TARGET=http://127.0.0.1:8090
IOARRDATA_CORE_PROXY_TARGET=http://127.0.0.1:7000
IOARRDATA_GPS_PROXY_TARGET=http://127.0.0.1:7001
IOARRDATA_SENSOR_PROXY_TARGET=http://127.0.0.1:7002
```

Standardwerte · [`src/config/moduleRegistry.ts`](src/config/moduleRegistry.ts) · [`vite.config.ts`](vite.config.ts)

Authentifizierte Anfragen nutzen die Sitzung des Bedieners unter derselben Herkunft. In Produktion übersetzen oauth2-proxy und APISIX die HttpOnly-Sitzung in ein Bearer-Token. IoARRHost, IoARRIoT und alle drei IoARRData-Dienste validieren es vor der Rollenprüfung. **Speichern Sie niemals Token in `VITE_*`.** Vite übernimmt diese Werte in das öffentliche JavaScript-Paket.

Nginx Basic Auth schützt eine Test-URL, liefert aber weder OIDC-Identität noch Modulrollen. Auf einem VPS mit Basic Auth allein funktionieren öffentliche Prüfungen. Anwendungen, Datensätze, wissenschaftliche Metadaten, Ereignisse und IAM liefern `401`. Richten Sie [OIDC und oauth2-proxy](../../docs/de/03-access.md) vor externen Änderungen ein. Verwenden Sie niemals ein gemeinsames Administratortoken für mehrere Browser.

## Funktionsumfang

### Navigation und Geräte

Die Startseite zeigt IoARRHost, IoARRIoT und IoARRData. Über die Seitenleiste öffnen Sie Arbeitsbereiche mit dem teilbaren Link `#/modules/{module}/{area}`. Beim Neuladen und beim Vor- und Zurückblättern bleibt die Auswahl erhalten. Die Konsole prüft alle fünf APIs und unterscheidet Ladevorgang, leere Ergebnisse, Lesezugriff, abgelaufene Sitzung und API-Fehler.

IoARRIoT speichert Geräteregistrierungen, prüft Bedingungen bei Konfigurationsänderungen und verlangt eine Bestätigung vor der Stilllegung. Der Server übernimmt die Suche und begrenzt die Seitengröße unter `/ioarriot/api/devices`. Änderungen nutzen starke ETags der Revision.

### Anwendungen, Bereitstellungen und Routen

Legen Sie Anwendungen in IoARRHost an. Änderungen der Metadaten und die Veröffentlichung verwenden das angezeigte starke ETag. Bei `412` bleiben Eingaben erhalten, bis Sie die aktuelle Revision neu laden und prüfen. Die Veröffentlichung fixiert die Metadaten. Die Bereitstellung erfordert eine eigene Anfrage für Version und Umgebung.

Bereitstellung, Konfiguration, Skalierung, Start, Stopp, Neustart und Entfernen erfordern starke ETags und eindeutige Idempotenzschlüssel. Die Konsole trennt Soll- und Istzustand und fragt eingereihte Vorgänge ab, bis der Abgleich Erfolg oder Fehlschlag bestätigt.

Für jede Komponente sehen Sie Status, Skalierungsregeln und begrenzte Protokollauszüge. Konfigurieren Sie nicht vertrauliche Umgebungsvariablen und logische Verweise, die der Server auflöst. Der Browser erfasst keine Geheimnisse, Tresorpfade, Kubernetes-Secret-Namen oder Bearer-Token.

Routenmetadaten sind schreibgeschützt. Prüfen Sie die APISIX-Vorschau mit `dry_run` und bestätigen Sie die Veröffentlichung mit dem starken ETag der Vorschau in `If-Match`. Geänderte oder fremde Vorschauen sind ungültig. Deaktivierte Module sperren beide Aktionen.

### Datensätze und wissenschaftliche Beobachtungen

Im Bereich IoARRData verwaltet das Personal IoARRHost-Katalogeinträge und Zugriffslisten über `/ioarrhost/api/hosting/dataset-principals/`. Einträge lassen sich anlegen, bearbeiten und nach Bestätigung löschen. Änderungen und Löschungen erfordern das angezeigte ETag in `If-Match`. Nur IoARRHost-Superuser können OIDC-Aussteller und Subjekt zuordnen. Das Formular erfasst keine Zugangsdaten, Client-Geheimnisse, API-Schlüssel oder Token.

Die Listen regeln nur die Sichtbarkeit im IoARRHost-Katalog. IoARRData prüft den Ereigniszugriff für Personal und Administratoren separat für den gesamten Dienst, unabhängig von Datensatz und Zeile.

- **Experimente** — Das Personal kann Experimente anlegen, lesen, ändern und löschen. Jedes Experiment verweist auf eine vorhandene Projekt-UUID und eine geprüfte Liste von UUIDs beobachteter Objekte.
- **Sensoren** — Das Personal verwaltet Metadaten allgemeiner und GPS-Sensoren. Messwerte, Positionen oder Verknüpfungen mit beobachteten Objekten verhindern das Löschen.
- **GPS / Sensor** — Die 20 neuesten Beobachtungen sind schreibgeschützt. Mit `summary=true` entfallen die Felder `payload` und `metadata`.

### Grenzen und Produktionsfreigabe

Der Demomodus simuliert Messgrößen und Abläufe. Die APIs liefern den aktuellen Status sowie Geräte, Anwendungen, Bereitstellungen, Routen, Datensätze, Experimente, Sensoren, GPS und Rechte. Eigene Domains, Mandantenkontingente, Karten, Massenimport und -erfassung, Aufbewahrungs- und Routingregeln, Datenherkunft, Auditnachweise, Abrechnung und Support erfordern noch stabile APIs.

Entwicklungstests allein reichen für den Produktionsbetrieb nicht aus. Beachten Sie die [Freigabekriterien](../../docs/production-readiness.md) für OIDC-Rollenzuordnung, TLS, externe Geheimnisse am Gateway, persistente Datenbanken mit Sicherungen, Audit und Ratenbegrenzung.
