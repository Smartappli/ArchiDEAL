# IoARRInterface

[English](README.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Nederlands** · [Español](README.es.md) · [Português](README.pt.md)

[![Component CI](https://github.com/Smartappli/IoARR/actions/workflows/components.yml/badge.svg?branch=main)](https://github.com/Smartappli/IoARR/actions/workflows/components.yml) [![GitHub Pages](https://img.shields.io/badge/docs-IoARR-006451)](https://smartappli.github.io/IoARR/)

[IoARR](../../README.nl.md) · [Handleiding](https://smartappli.github.io/IoARR/nl/) · [Interactieve practica](https://smartappli.github.io/IoARR/lab.html#nl/31-revisions)

In IoARRInterface kunt u een station opzoeken, een uitrol volgen of een dataset vinden. De console stuurt elk verzoek door naar de module die de gegevens beheert. Hieronder ziet u welke API elke taak afhandelt.

- [IoARRHost](../IoARRHost/README.nl.md) — applicatiecatalogus, onveranderlijke versiegegevens, asynchrone afstemming in Kubernetes, APISIX-routes en statuscontroles.
- [IoARRIoT](../IoARRIoT/README.nl.md) — apparaten, telemetrie en verwerking aan de rand van het netwerk.
- [IoARRData](../IoARRData/README.nl.md) — gegevensinvoer, catalogisering en herkomst van gegevens.
- [IoARRInterface](../../docs/nl/06-interface.md) — navigatie tussen de functies die de API’s aanbieden.

## Technologie

De console gebruikt Vite, React en TypeScript. Eén centraal stijlblad past de indeling aan het schermformaat aan.

## Lokaal ontwikkelen

Voer de volgende opdrachten uit in `components/IoARRInterface`.

```bash
npm install
npm run dev
```

Open [http://127.0.0.1:5173](http://127.0.0.1:5173).

## Tests en continue integratie

```bash
npm run typecheck
npm run test:unit
npm run test:integration
npm run test:coverage
npm run build
```

De unittests controleren de verbindingen, de API-client voor dezelfde oorsprong, mislukte aanmeldingen en de uniforme verwerking van API-fouten. Integratietests tonen de React-console met gecontroleerde antwoorden van de drie diensten. Ze testen navigatie, lezen en schrijven zonder bearertokens aan de browsercode bloot te stellen.

Start na de build de voorbeeldserver op poort `4173`.

```bash
npm run preview -- --host 127.0.0.1
```

Activeer in een tweede terminal de virtuele Python-omgeving en voer Selenium uit. GitHub Actions controleert ook types, tests en builds bij pull requests en pushes naar `main`.

```bash
python -m pip install -r requirements-e2e.txt
npm run test:selenium
```

## Lokale modulediensten

Configureer elke module volgens het bijbehorende README-bestand. Voer elk paar opdrachten uit in een apart PowerShell-venster vanuit `components/IoARRInterface`. Als een API stopt, blijft de console beschikbaar en geeft ze de verbinding als offline weer.

```powershell
Set-Location ../IoARRHost
docker compose up

Set-Location ../IoARRIoT
docker compose -f docker-compose.yml -f docker-compose.dev.yml up management-console

Set-Location ../IoARRData
docker compose up core gps sensor
```

## API-configuratie

De Vite-ontwikkelserver stuurt deze paden standaard door.

```text
/ioarrhost       -> http://127.0.0.1:8000
/ioarriot        -> http://127.0.0.1:8090
/ioarrdata/core  -> http://127.0.0.1:7000
/ioarrdata/gps   -> http://127.0.0.1:7001
/ioarrdata/sensor -> http://127.0.0.1:7002
```

Maak `.env.local` alleen aan als de diensten elders draaien.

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

Standaardwaarden · [`src/config/moduleRegistry.ts`](src/config/moduleRegistry.ts) · [`vite.config.ts`](vite.config.ts)

Geauthenticeerde aanvragen gebruiken de beheerderssessie van dezelfde oorsprong. In productie zetten oauth2-proxy en APISIX de HttpOnly-sessie om in een bearertoken. IoARRHost, IoARRIoT en de drie IoARRData-diensten valideren het voordat ze de rollen controleren. **Zet nooit een token in `VITE_*`.** Vite neemt deze waarden op in de openbare bundel.

Nginx Basic Auth beveiligt een test-URL zonder OIDC-identiteit of modulerollen toe te kennen. Op een VPS met alleen Basic Auth werken de openbare controles, maar applicaties, datasets, wetenschappelijke metadata, gebeurtenissen en IAM geven `401` terug. Configureer [OIDC en oauth2-proxy](../../docs/nl/03-access.md) voordat je externe wijzigingen toestaat. Deel nooit een beheerderstoken tussen browsers.

## Beschikbare functies

### Navigatie en apparaten

De startpagina toont IoARRHost, IoARRIoT en IoARRData. De zijbalk opent deelbare werkruimten via `#/modules/{module}/{area}`. De selectie blijft behouden bij vernieuwen en bij vooruit- en teruggaan. De console controleert de vijf API’s en toont afzonderlijke meldingen voor laden, lege resultaten, alleen-lezen, verlopen sessies en API-fouten.

IoARRIoT bewaart apparaatregistraties, past voorwaardelijke configuratiewijzigingen toe en vraagt om bevestiging voor het uitfaseren. De server verzorgt zoeken en paginering met begrensde paginagrootte via `/ioarriot/api/devices`. Wijzigingen gebruiken sterke revisie-ETags.

### Applicaties, implementaties en routes

Maak applicaties aan in IoARRHost. Wijzigingen van metadata en de publicatie van versies gebruiken de getoonde sterke ETag. Bij `412` blijven je invoergegevens behouden tot je de huidige revisie opnieuw laadt en controleert. Publicatie legt de metadata vast. Voor een implementatie kies je in een aparte aanvraag de versie en de omgeving.

Implementeren, configureren, schalen, starten, stoppen, herstarten en verwijderen vereisen sterke ETags en unieke idempotentiesleutels. De console toont de gewenste en waargenomen toestand afzonderlijk en volgt de wachtrij tot de afstemming het resultaat bevestigt.

Elke component toont de status, schaalregels en begrensde logfragmenten. Configureer niet-gevoelige omgevingsvariabelen en logische verwijzingen die de server omzet. De browser verzamelt geen geheime waarden, kluispaden, namen van Kubernetes Secrets of bearertokens.

Routemetadata zijn alleen leesbaar. Bekijk de APISIX-route met `dry_run` en bevestig publicatie met de sterke ETag van de voorvertoning in `If-Match`. Gewijzigde voorvertoningen of die van andere modules zijn ongeldig. Uitgeschakelde modules blokkeren beide acties.

### Datasets en wetenschappelijke waarnemingen

In de IoARRData-werkruimte beheert bevoegd personeel de IoARRHost-catalogus en toegangslijsten via `/ioarrhost/api/hosting/dataset-principals/`. Je kunt items aanmaken, bewerken en na bevestiging verwijderen. Bewerken en verwijderen vereisen de getoonde ETag in `If-Match`. Alleen IoARRHost-supergebruikers kunnen een OIDC-uitgever en -subject vastleggen. Het formulier vraagt nooit om inloggegevens, clientgeheimen, API-sleutels of tokens.

De lijsten regelen alleen de zichtbaarheid in de IoARRHost-catalogus. IoARRData controleert de toegang van personeel en beheerders tot gebeurtenissen apart voor de hele dienst, onafhankelijk van dataset en rij.

- **Experimenten** — Personeel kan experimenten aanmaken, lezen, wijzigen en verwijderen. Elk experiment verwijst naar een bestaande project-UUID en een gevalideerde lijst van UUID’s van waargenomen objecten.
- **Sensoren** — Personeel beheert metadata van algemene en GPS-sensoren. Metingen, posities of koppelingen met waargenomen objecten blokkeren verwijdering.
- **GPS / Sensor** — De 20 recentste waarnemingen zijn alleen leesbaar. Met `summary=true` laat de API de velden `payload` en `metadata` weg.

### Beperkingen en productievoorwaarden

De demo simuleert statistieken en werkprocessen. De API’s leveren de actuele status, apparaten, applicaties, implementaties, routes, datasets, experimenten, sensoren, GPS en rechten. Eigen domeinen, tenantquota, kaarten, bulkimport en -verzameling, bewaar- en routeringsregels, gegevensherkomst, auditgegevens, facturatie en ondersteuning wachten op stabiele API’s.

Ontwikkeltests alleen volstaan niet voor productie. Volg de [productievoorwaarden](../../docs/production-readiness.md) voor OIDC-rollen, TLS, externe geheimen bij de gateway, persistente databases met back-ups, audits en snelheidslimieten.
