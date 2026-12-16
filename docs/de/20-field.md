# Workshop · Feldstation abnehmen

[ArchiDEAL](README.md) · [Français](../fr/20-field.md) · [English](../en/20-field.md) · **Deutsch** · [Nederlands](../nl/20-field.md) · [Español](../es/20-field.md) · [Português](../pt/20-field.md)

**A · 60 Min.** — Ein Techniker installiert B17. Eine Analystin muss zwei Zustellungen einer Messung erkennen.

## Vorbereitung · 10 Min.

Starten Sie A zu zweit. Notieren Sie Commit, Port und UTC-Zeit. Eine Person sendet, die andere prüft die erwarteten Abrufe.

## Versuch · 25 Min.

[Gerät ohne Änderungsverlust registrieren](11-registry.md) · [Position und Temperatur senden](12-events.md) · [Übung 1 · Wie viele Messwerte?](30-replay.md) · [Übung 2 · Konflikt erkennen](31-revisions.md)

Legen Sie ein Testgerät an und simulieren Sie einen Konflikt. Senden Sie beide Messungen mit der MQTT-Testkennung. Protokollieren Sie beide Kennungen getrennt. Register und Eingang werden unabhängig geprüft.

## Gegenseitige Prüfung · 15 Min.

Tauschen Sie die Rollen. Wiederholen Sie GPS und vergleichen Sie MQTT- und Kafka-Topics, HTTP-Antworten und Zeilenzahlen. Warum reicht HTTP 200 auf der Startseite nicht aus?

## Ergebnis · 10 Min.

Geben Sie einen Vorher-Nachher-Vergleich mit drei Sendungen, zwei Messungen und Konflikt 412 ab. Legen Sie das Testgerät still und starten Sie `make down`.

| Kriterium | Punkte |
| --- | --- |
| Reproduzierbares Ergebnis mit Version und Umgebung | 4 |
| Prüfbarer Nachweis ohne Zugangsdaten | 3 |
| Erklärung, Grenzen und Aufräumen | 3 |

---

← [GPS-Quelle per HTTP anbinden](16-http.md) · [ArchiDEAL](README.md) · [Workshop · Stumme Kamera untersuchen](21-streaming.md) →
