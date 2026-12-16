# Workshop · Onderzoek een stille camera

[IoARR](README.md) · [Français](../fr/21-streaming.md) · [English](../en/21-streaming.md) · [Deutsch](../de/21-streaming.md) · **Nederlands** · [Español](../es/21-streaming.md) · [Português](../pt/21-streaming.md)

**B · 60 min** — De temperatuurmetingen van B17 komen nog binnen, maar de laatste video ontbreekt. Een collega vermoedt een probleem met RustFS. Kunt u uit het camerabericht afleiden of de opname de opslag heeft bereikt?

## Voorbereiding · 10 min

Verdeel inname, verwerking en opslag. Bereid B vooraf voor en teken beide berichtroutes.

## Proef · 25 min

[Een eerdere objectversie terughalen](13-rustfs.md) · [Volg een Flink-taak tot de opslag](14-stream.md) · [Practicum 3 · Een versie herstellen](32-storage.md) · [Practicum 5 · Actualiteit meten](34-lag.md)

Start de Flink-test. Noteer ontbrekende velden in `dlq.events`, de `source_event_id` van de sensor en het laatste checkpointpad. Controleer alle vier `UP`-reeksen.

## Onderlinge controle · 15 min

In het geweigerde bericht ontbreken `bucket`, `format` en `object_key`. Vraag de afzender die velden in te vullen. Laat het opslagteam daarna precies dat object opvragen. Wat bewijst die leesactie dat een voltooid Flink-checkpoint niet kan aantonen?

## Resultaat · 10 min

Lever een tijdlijn en een te corrigeren metadatavoorbeeld in. Bewaar de afwijzing en stop B.

| Criterium | Punten |
| --- | --- |
| Herhaalbaar resultaat met versie en omgeving | 4 |
| Controleerbaar bewijs zonder toegangsgegevens | 3 |
| Verklaring, beperkingen en opruimen | 3 |

---

← [Workshop · Een veldstation opleveren](20-field.md) · [IoARR](README.md) · [Workshop · Beslissen over dienstherstel](22-recovery.md) →
