# Workshop · Stumme Kamera untersuchen

[IoARR](README.md) · [Français](../fr/21-streaming.md) · [English](../en/21-streaming.md) · **Deutsch** · [Nederlands](../nl/21-streaming.md) · [Español](../es/21-streaming.md) · [Português](../pt/21-streaming.md)

**B · 60 Min.** — Die Temperaturwerte von B17 treffen weiter ein, doch das letzte Video fehlt. Ein Kollege vermutet ein Problem mit RustFS. Lässt sich anhand der Kameranachricht feststellen, ob die Aufnahme den Speicher erreicht hat?

## Vorbereitung · 10 Min.

Verteilen Sie Eingang, Verarbeitung und Speicherung. Bereiten Sie B vorab vor und zeichnen Sie beide Nachrichtenwege.

## Versuch · 25 Min.

[Frühere Objektversion abrufen](13-rustfs.md) · [Einen Flink-Job bis zum Speicher verfolgen](14-stream.md) · [Übung 3 · Version wiederherstellen](32-storage.md) · [Übung 5 · Aktualität messen](34-lag.md)

Starten Sie den Flink-Test. Erfassen Sie fehlende Felder in `dlq.events`, die `source_event_id` des Sensors und den letzten Checkpoint-Pfad. Prüfen Sie alle vier `UP`-Reihen.

## Gegenseitige Prüfung · 15 Min.

In der abgewiesenen Nachricht fehlen `bucket`, `format` und `object_key`. Bitten Sie das sendende Team, diese Felder zu ergänzen. Lassen Sie dann das Speicherteam genau dieses Objekt lesen. Was belegt dieser Lesezugriff, das ein abgeschlossener Flink-Checkpoint offenlässt?

## Ergebnis · 10 Min.

Geben Sie eine Zeitleiste und ein zu korrigierendes Metadatenbeispiel ab. Bewahren Sie die Ablehnung auf und stoppen Sie B.

| Kriterium | Punkte |
| --- | --- |
| Reproduzierbares Ergebnis mit Version und Umgebung | 4 |
| Prüfbarer Nachweis ohne Zugangsdaten | 3 |
| Erklärung, Grenzen und Aufräumen | 3 |

---

← [Workshop · Feldstation abnehmen](20-field.md) · [IoARR](README.md) · [Workshop · Wiederanlauf freigeben](22-recovery.md) →
