# Workshop · Een veldstation opleveren

[ArchiDEAL](README.md) · [Français](../fr/20-field.md) · [English](../en/20-field.md) · [Deutsch](../de/20-field.md) · **Nederlands** · [Español](../es/20-field.md) · [Português](../pt/20-field.md)

**A · 60 min** — Een technicus installeert B17. Een analist moet twee afleveringen van één meting herkennen.

## Voorbereiding · 10 min

Start A per twee. Noteer commit, poort en UTC-tijd. Eén persoon publiceert, de andere voorspelt en controleert de resultaten.

## Proef · 25 min

[Een apparaat registreren zonder wijzigingen te verliezen](11-registry.md) · [Een positie en een temperatuur publiceren](12-events.md) · [Practicum 1 · Hoeveel metingen?](30-replay.md) · [Practicum 2 · Een conflict herkennen](31-revisions.md)

Maak een testapparaat en simuleer een conflict. Publiceer beide metingen met de MQTT-test-ID. Noteer de twee ID’s apart. Register en inname worden onafhankelijk getest.

## Onderlinge controle · 15 min

Wissel van rol. Herhaal GPS en vergelijk MQTT- en Kafka-topics, HTTP-antwoorden en rijen. Waarom volstaat HTTP 200 op de startpagina niet?

## Resultaat · 10 min

Lever een vergelijking met drie publicaties, twee metingen en conflict 412 in. Trek de testregistratie in en voer `make down` uit.

| Criterium | Punten |
| --- | --- |
| Herhaalbaar resultaat met versie en omgeving | 4 |
| Controleerbaar bewijs zonder toegangsgegevens | 3 |
| Verklaring, beperkingen en opruimen | 3 |

---

← [Een gps-bron koppelen via HTTP](16-http.md) · [ArchiDEAL](README.md) · [Workshop · Onderzoek een stille camera](21-streaming.md) →
