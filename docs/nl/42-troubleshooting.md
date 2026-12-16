# Problemen per symptoom oplossen

[IoARR](README.md) · [Français](../fr/42-troubleshooting.md) · [English](../en/42-troubleshooting.md) · [Deutsch](../de/42-troubleshooting.md) · **Nederlands** · [Español](../es/42-troubleshooting.md) · [Português](../pt/42-troubleshooting.md)

Kies één ontbrekende meting. Noteer de identificatiecode, de omgeving, de dienst en het tijdstip in UTC. Zoek de eerste fout in die periode. Verwijder geheimen, cookies en persoonsgegevens voordat u een deel van het logboek deelt.

```bash
docker compose config --services
docker compose ps --all
docker compose logs --tail 50 --timestamps apisix mqtt-kafka-bridge
```

| Symptoom | Controle en actie |
| --- | --- |
| A · `.env already exists` | Bewaar het bestand. Vergelijk variabelenamen en voer `make config` uit. |
| A · `Exited (0)` | Controleer het resultaat van `apisix-bootstrap` en `kafka-init` in de logs. Deze taken eindigen normaal. |
| A · `502 / 503` | Controleer doeldienst, DNS en padvoorvoegsel. Lees `docker compose logs --tail 60 apisix`. |
| A · `403` | Controleer route en rol. Een beveiligde verzameling hoort anonieme toegang te weigeren. |
| A · `412` | Lees de revisie opnieuw, vergelijk inhoud en combineer handmatig. |
| B · `AccessDenied` | Controleer beide RustFS-sleutels, klok en ondertekende host. API 9000 en console 9001 zijn verschillend. |
| B · `completed = 0` | Wacht op beide TaskManagers. Controleer `rustfs-init`, bucket en laatste fout. |
| C · `NO-GO` | Noteer ontbrekend bewijs en eigenaar. Controleer de getekende versie opnieuw. |

## Reproduceren en afsluiten

Herhaal het scenario en vergelijk dezelfde meting vóór en na herstel. Bewaar commit, resultaten en beperkingen. Een lege wachtrij na een herstart bewijst geen levering.

[Eerste lokale sessie](10-start.md) · [Volg een Flink-taak tot de opslag](14-stream.md) · [Bewaking van browser tot PostgreSQL](04-operations.md)

---

← [Back-up en herstel](41-recovery.md) · [IoARR](README.md) · [Reageren op de 25 Kubernetes-meldingen](43-alerts.md) →
