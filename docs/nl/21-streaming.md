# Workshop · Onderzoek een stille camera

[ArchiDEAL](README.md) · [Français](../fr/21-streaming.md) · [English](../en/21-streaming.md) · [Deutsch](../de/21-streaming.md) · **Nederlands** · [Español](../es/21-streaming.md) · [Português](../pt/21-streaming.md)

**B · 60 min** — Sensoren werken, maar de camera levert geen bruikbare video. Onderscheid een contractfout van een opslagstoring.

## Voorbereiding · 10 min

Verdeel inname, verwerking en opslag. Bereid B vooraf voor en teken beide berichtroutes.

## Proef · 25 min

[Een eerdere objectversie terughalen](13-rustfs.md) · [Volg een Flink-taak tot de opslag](14-stream.md) · [Practicum 3 · Een versie herstellen](32-storage.md) · [Practicum 5 · Actualiteit meten](34-lag.md)

Start de Flink-test. Noteer ontbrekende velden in `dlq.events`, de `source_event_id` van de sensor en het laatste checkpointpad. Controleer alle vier `UP`-reeksen.

## Onderlinge controle · 15 min

Onder meer `bucket`, `format` en `object_key` ontbreken. Vraag naar bewijs van opslag. Een S3-lezing en een voltooid checkpoint zijn afzonderlijke signalen.

## Resultaat · 10 min

Lever een tijdlijn en een te corrigeren metadatavoorbeeld in. Bewaar de afwijzing en stop B.

| Criterium | Punten |
| --- | --- |
| Herhaalbaar resultaat met versie en omgeving | 4 |
| Controleerbaar bewijs zonder toegangsgegevens | 3 |
| Verklaring, beperkingen en opruimen | 3 |

---

← [Workshop · Een veldstation opleveren](20-field.md) · [ArchiDEAL](README.md) · [Workshop · Beslissen over dienstherstel](22-recovery.md) →
