# Sicherung und Wiederherstellung

[IoARR](README.md) · [Français](../fr/41-recovery.md) · [English](../en/41-recovery.md) · **Deutsch** · [Nederlands](../nl/41-recovery.md) · [Español](../es/41-recovery.md) · [Português](../pt/41-recovery.md)

Wie viele Minuten an Messdaten dürfen verloren gehen? Wie lange kann das Team auf die Wiederaufnahme der Arbeit warten? Die erste Antwort bestimmt den maximal tolerierbaren Datenverlust (RPO), die zweite die angestrebte Wiederherstellungszeit (RTO). Halten Sie alle Zeiten in UTC fest und vergleichen Sie den Test mit den folgenden Kubernetes-Zielen.

| Dienst | RPO | RTO | Nachweis |
| --- | --- | --- | --- |
| PostgreSQL | 5 min | 60 min | Zeitpunktwiederherstellung, Revisionen und Stilllegungen geprüft |
| Kafka | 5 min | 2 h | Partitionen, Rechte und Konsumenten-Offsets |
| MQTT | 15 min | 60 min | Verbindungsaufbau und dauerhafte Sitzung |
| etcd | 1 h | 30 min | Snapshot und Routenbestand |
| Valkey | 15 min | 30 min | Lesen, Schreiben und neue Sitzung |

## Reihenfolge der isolierten Wiederherstellung

```mermaid
flowchart TD
  A["Schreibzugriffe stoppen"] --> B["DNS · KMS · OIDC"]
  B --> C[PostgreSQL] --> D[Kafka] --> E[MQTT]
  E --> F["Valkey · etcd"] --> G["Kubernetes-Controller"]
  G --> H["Dienste und Routen"]
  H --> I["Prüfen und schrittweise freigeben"]
```

1. Isolieren Sie den ursprünglichen Schreiber, um zwei aktive Standorte zu vermeiden. Sichern Sie Kopien, Offsets, Inventare und Protokolle vor Änderungen.

2. Stellen Sie isoliert wieder her. Vergleichen Sie gespeicherte IDs mit wiederholten Ereignissen. Prüfen Sie dynamische IoARRHost-Routen, Sitzungen und Betriebsrechte getrennt.

3. Prüfen Sie vor der Freigabe Lesen und kontrolliertes Schreiben. Dokumentieren Sie Verlust und Dauer. Üben Sie monatlich die Wiederherstellung und vierteljährlich den Regionsausfall.

**B · RustFS** — Sichern Sie Versionen, Metadaten und Löschmarker außerhalb des Hosts. Bewahren Sie alle referenzierten Flink-Savepoint-Dateien auf. Testen Sie den Neustart mit der isolierten Kopie.

[Workshop · Wiederanlauf freigeben](22-recovery.md) · [Übung 6 · Wiederherstellungspunkt wählen](35-release.md)

---

← [Einstellungen, Versionen und Befehle](40-config.md) · [IoARR](README.md) · [Fehlersuche nach Symptom](42-troubleshooting.md) →
