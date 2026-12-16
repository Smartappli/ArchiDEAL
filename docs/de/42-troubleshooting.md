# Fehlersuche nach Symptom

[IoARR](README.md) · [Français](../fr/42-troubleshooting.md) · [English](../en/42-troubleshooting.md) · **Deutsch** · [Nederlands](../nl/42-troubleshooting.md) · [Español](../es/42-troubleshooting.md) · [Português](../pt/42-troubleshooting.md)

Wählen Sie eine fehlende Messung aus. Notieren Sie Kennung, Umgebung, Dienst und Uhrzeit in UTC. Suchen Sie nach dem ersten Fehler in diesem Zeitraum. Entfernen Sie Zugangsdaten, Cookies und personenbezogene Daten, bevor Sie einen Protokollauszug weitergeben.

```bash
docker compose config --services
docker compose ps --all
docker compose logs --tail 50 --timestamps apisix mqtt-kafka-bridge
```

| Symptom | Prüfung und Maßnahme |
| --- | --- |
| A · `.env already exists` | Datei behalten. Variablennamen prüfen und `make config` starten. |
| A · `Exited (0)` | Bei `apisix-bootstrap` und `kafka-init` Erfolg im Log prüfen. Diese Jobs enden regulär. |
| A · `502 / 503` | Zieldienst, DNS und Pfadpräfix prüfen. `docker compose logs --tail 60 apisix` lesen. |
| A · `403` | Route und Rolle feststellen. Geschützte Daten müssen anonyme Abrufe ablehnen. |
| A · `412` | Revision neu lesen, Inhalte vergleichen und manuell zusammenführen. |
| B · `AccessDenied` | Prüfen Sie RustFS-Schlüssel, Uhr und signierten Host. API 9000 und Konsole 9001 unterscheiden. |
| B · `completed = 0` | Auf beide TaskManager warten. `rustfs-init`, Bucket und letzten Fehler prüfen. |
| C · `NO-GO` | Fehlenden Nachweis und Verantwortliche festhalten. Signierte Version erneut prüfen. |

## Reproduzieren und abschließen

Wiederholen Sie den ursprünglichen Fall und vergleichen Sie denselben Messwert vor und nach der Korrektur. Dokumentieren Sie Commit, Ergebnisse und Grenzen. Eine leere Warteschlange nach Neustart belegt keine Zustellung.

[Erster lokaler Start](10-start.md) · [Einen Flink-Job bis zum Speicher verfolgen](14-stream.md) · [Überwachung vom Browser bis PostgreSQL](04-operations.md)

---

← [Sicherung und Wiederherstellung](41-recovery.md) · [IoARR](README.md) · [Auf die 25 Kubernetes-Alarme reagieren](43-alerts.md) →
