# Workshop · Wiederanlauf freigeben

[ArchiDEAL](README.md) · [Français](../fr/22-recovery.md) · [English](../en/22-recovery.md) · **Deutsch** · [Nederlands](../nl/22-recovery.md) · [Español](../es/22-recovery.md) · [Português](../pt/22-recovery.md)

**C · 60 Min.** — Planspiel ohne Clusterzugriff. Um 10:00 UTC fällt die Hauptregion aus.

## Vorbereitung · 10 Min.

Bestimmen Sie Einsatzleitung, Datenverantwortliche und Beobachter. Geprüfte Kopien liegen um 09:57 für PostgreSQL, 09:51 für Kafka und 09:20 für etcd vor.

## Versuch · 25 Min.

[Kubernetes ohne Bereitstellung prüfen](15-render.md) · [Übung 4 · Fehlerbudget berechnen](33-budget.md) · [Übung 6 · Wiederherstellungspunkt wählen](35-release.md) · [Sicherung und Wiederherstellung](41-recovery.md)

Schätzen Sie den möglichen Verlust je Dienst. Skizzieren Sie Schreibstopp, isolierte Wiederherstellung und Abgleich der Kafka-Offsets mit gespeicherten Zeilen.

## Gegenseitige Prüfung · 15 Min.

Die Oberfläche liefert HTTP 200. Halten Sie die Freigabe zurück. Kafka liegt neun statt höchstens fünf Minuten zurück. Suchen Sie eine neuere Kopie und zählen Sie fehlende Ereignisse.

## Ergebnis · 10 Min.

Dokumentieren Sie Zeitpunkt, Abweichungen, offene Prüfungen, Freigabeverantwortung und nächsten Prüftermin.

| Kriterium | Punkte |
| --- | --- |
| Reproduzierbares Ergebnis mit Version und Umgebung | 4 |
| Prüfbarer Nachweis ohne Zugangsdaten | 3 |
| Erklärung, Grenzen und Aufräumen | 3 |

---

← [Workshop · Stumme Kamera untersuchen](21-streaming.md) · [ArchiDEAL](README.md) · [Übung 1 · Wie viele Messwerte?](30-replay.md) →
