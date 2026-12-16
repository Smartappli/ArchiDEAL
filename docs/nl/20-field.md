# Workshop · Een veldstation opleveren

[IoARR](README.md) · [Français](../fr/20-field.md) · [English](../en/20-field.md) · [Deutsch](../de/20-field.md) · **Nederlands** · [Español](../es/20-field.md) · [Português](../pt/20-field.md)

**A · 60 min** — U hebt B17 net in het veld geïnstalleerd. Na een verbindingsstoring stuurt het station zijn gps-positie opnieuw. Laat het onderzoeksteam vóór de analyse zien hoe het kan nagaan of de positie dubbel is geteld.

## Voorbereiding · 10 min

Start A per twee. Noteer commit, poort en UTC-tijd. Eén persoon publiceert, de andere voorspelt en controleert de resultaten.

## Proef · 25 min

[Een apparaat registreren zonder wijzigingen te verliezen](11-registry.md) · [Een positie en een temperatuur publiceren](12-events.md) · [Practicum 1 · Hoeveel metingen?](30-replay.md) · [Practicum 2 · Een conflict herkennen](31-revisions.md)

Maak een testapparaat en simuleer een conflict. Publiceer beide metingen met de MQTT-test-ID. Noteer de twee ID’s apart. Register en inname worden onafhankelijk getest.

## Onderlinge controle · 15 min

Wissel van rol. Voorspel hoeveel rijen u zult zien voordat u de gps-positie opnieuw verstuurt. Vergelijk de MQTT- en Kafka-topics, de HTTP-antwoorden en het aantal rijen. De startpagina geeft code 200 terug. Van welke meting weet u daardoor zeker dat ze is opgeslagen?

## Resultaat · 10 min

Lever een vergelijking met drie publicaties, twee metingen en conflict 412 in. Trek de testregistratie in en voer `make down` uit.

| Criterium | Punten |
| --- | --- |
| Herhaalbaar resultaat met versie en omgeving | 4 |
| Controleerbaar bewijs zonder toegangsgegevens | 3 |
| Verklaring, beperkingen en opruimen | 3 |

---

← [Een gps-bron koppelen via HTTP](16-http.md) · [IoARR](README.md) · [Workshop · Onderzoek een stille camera](21-streaming.md) →
