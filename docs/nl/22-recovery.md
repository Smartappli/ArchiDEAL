# Workshop · Beslissen over dienstherstel

[IoARR](README.md) · [Français](../fr/22-recovery.md) · [English](../en/22-recovery.md) · [Deutsch](../de/22-recovery.md) · **Nederlands** · [Español](../es/22-recovery.md) · [Português](../pt/22-recovery.md)

**C · 60 min** — Om 10.00 uur UTC valt de primaire regio uit. Het team wil weer gegevens wegschrijven. Welke informatie hebt u nodig om daar toestemming voor te geven? Bespreek het incident aan de hand van de gegevens hieronder. U hebt geen toegang tot het cluster nodig.

## Voorbereiding · 10 min

Wijs incidentleider, gegevensbeheerder en waarnemer aan. De gecontroleerde kopieën zijn van 09.57 voor PostgreSQL, 09.51 voor Kafka en 09.20 voor etcd.

## Proef · 25 min

[Kubernetes onderzoeken zonder uitrol](15-render.md) · [Practicum 4 · Een foutbudget berekenen](33-budget.md) · [Practicum 6 · Een herstelpunt kiezen](35-release.md) · [Back-up en herstel](41-recovery.md)

Schat het verlies per dienst. Teken de schrijfstop, het geïsoleerde herstel en de vergelijking van Kafka-offsets met opgeslagen rijen.

## Onderlinge controle · 15 min

De waarnemer kan de console weer openen en meldt HTTP 200. Mag het team nu weer schrijven? Wacht nog even. De Kafka-kopie is negen minuten oud, vier minuten ouder dan afgesproken. Zoek een recentere kopie en tel hoeveel gebeurtenissen nog ontbreken.

## Resultaat · 10 min

Leg tijd, afwijkingen, open controles, verantwoordelijke en volgend overleg vast.

| Criterium | Punten |
| --- | --- |
| Herhaalbaar resultaat met versie en omgeving | 4 |
| Controleerbaar bewijs zonder toegangsgegevens | 3 |
| Verklaring, beperkingen en opruimen | 3 |

---

← [Workshop · Onderzoek een stille camera](21-streaming.md) · [IoARR](README.md) · [Practicum 1 · Hoeveel metingen?](30-replay.md) →
