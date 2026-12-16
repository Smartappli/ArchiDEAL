# Workshop · Wiederanlauf freigeben

[IoARR](README.md) · [Français](../fr/22-recovery.md) · [English](../en/22-recovery.md) · **Deutsch** · [Nederlands](../nl/22-recovery.md) · [Español](../es/22-recovery.md) · [Português](../pt/22-recovery.md)

**C · 60 Min.** — Um 10 Uhr UTC fällt die Hauptregion aus. Das Team möchte wieder Daten schreiben. Welche Nachweise brauchen Sie für Ihre Freigabe? Spielen Sie den Vorfall gemeinsam auf Papier durch. Sie benötigen keinen Zugang zum Cluster.

## Vorbereitung · 10 Min.

Bestimmen Sie Einsatzleitung, Datenverantwortliche und Beobachter. Geprüfte Kopien liegen um 09:57 für PostgreSQL, 09:51 für Kafka und 09:20 für etcd vor.

## Versuch · 25 Min.

[Kubernetes ohne Bereitstellung prüfen](15-render.md) · [Übung 4 · Fehlerbudget berechnen](33-budget.md) · [Übung 6 · Wiederherstellungspunkt wählen](35-release.md) · [Sicherung und Wiederherstellung](41-recovery.md)

Schätzen Sie den möglichen Verlust je Dienst. Skizzieren Sie Schreibstopp, isolierte Wiederherstellung und Abgleich der Kafka-Offsets mit gespeicherten Zeilen.

## Gegenseitige Prüfung · 15 Min.

Die beobachtende Person kann die Konsole wieder öffnen und meldet HTTP 200. Würden Sie Schreibzugriffe freigeben? Warten Sie noch. Die Kafka-Kopie ist neun Minuten alt und überschreitet das vereinbarte Limit um vier Minuten. Suchen Sie eine neuere Kopie und zählen Sie die noch fehlenden Ereignisse.

## Ergebnis · 10 Min.

Dokumentieren Sie Zeitpunkt, Abweichungen, offene Prüfungen, Freigabeverantwortung und nächsten Prüftermin.

| Kriterium | Punkte |
| --- | --- |
| Reproduzierbares Ergebnis mit Version und Umgebung | 4 |
| Prüfbarer Nachweis ohne Zugangsdaten | 3 |
| Erklärung, Grenzen und Aufräumen | 3 |

---

← [Workshop · Stumme Kamera untersuchen](21-streaming.md) · [IoARR](README.md) · [Übung 1 · Wie viele Messwerte?](30-replay.md) →
