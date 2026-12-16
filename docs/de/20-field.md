# Workshop · Feldstation abnehmen

[IoARR](README.md) · [Français](../fr/20-field.md) · [English](../en/20-field.md) · **Deutsch** · [Nederlands](../nl/20-field.md) · [Español](../es/20-field.md) · [Português](../pt/20-field.md)

**A · 60 Min.** — Sie haben B17 im Feld installiert. Nach einem Verbindungsabbruch sendet die Station ihre GPS-Position erneut. Zeigen Sie dem Forschungsteam, wie es vor der Auswertung prüfen kann, ob die Position doppelt gezählt wurde.

## Vorbereitung · 10 Min.

Starten Sie A zu zweit. Notieren Sie Commit, Port und UTC-Zeit. Eine Person sendet, die andere prüft die erwarteten Abrufe.

## Versuch · 25 Min.

[Gerät ohne Änderungsverlust registrieren](11-registry.md) · [Position und Temperatur senden](12-events.md) · [Übung 1 · Wie viele Messwerte?](30-replay.md) · [Übung 2 · Konflikt erkennen](31-revisions.md)

Legen Sie ein Testgerät an und simulieren Sie einen Konflikt. Senden Sie beide Messungen mit der MQTT-Testkennung. Protokollieren Sie beide Kennungen getrennt. Register und Eingang werden unabhängig geprüft.

## Gegenseitige Prüfung · 15 Min.

Tauschen Sie die Rollen. Schätzen Sie vor dem erneuten Senden der GPS-Position die Zahl der Zeilen. Vergleichen Sie die MQTT- und Kafka-Topics, die HTTP-Antworten und die Zeilenzahl. Die Startseite antwortet mit 200. Für welche Messung belegt das eine erfolgreiche Speicherung?

## Ergebnis · 10 Min.

Geben Sie einen Vorher-Nachher-Vergleich mit drei Sendungen, zwei Messungen und Konflikt 412 ab. Legen Sie das Testgerät still und starten Sie `make down`.

| Kriterium | Punkte |
| --- | --- |
| Reproduzierbares Ergebnis mit Version und Umgebung | 4 |
| Prüfbarer Nachweis ohne Zugangsdaten | 3 |
| Erklärung, Grenzen und Aufräumen | 3 |

---

← [GPS-Quelle per HTTP anbinden](16-http.md) · [IoARR](README.md) · [Workshop · Stumme Kamera untersuchen](21-streaming.md) →
