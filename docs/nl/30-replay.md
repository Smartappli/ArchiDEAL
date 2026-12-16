# Practicum 1 · Hoeveel metingen?

[ArchiDEAL](README.md) · [Français](../fr/30-replay.md) · [English](../en/30-replay.md) · [Deutsch](../de/30-replay.md) · **Nederlands** · [Español](../es/30-replay.md) · [Português](../pt/30-replay.md)

[Interactief lab](../index.html#nl/30-replay)

Een apparaat verzendt opnieuw na een onderbreking. Een letter staat voor een volledig bericht. Gelijke letters zijn identiek en verschillende hebben een andere inhoud.

## 1. Proef

Bereken per geval het aantal opgeslagen rijen vanaf een lege tabel. Tel de afleveringen apart.

```mermaid
flowchart LR
  X["Aflevering"] --> K[Kafka]
  K --> D{"Al opgeslagen?"}
  D --> Y["Ja · behouden"]
  D --> N["Nee · invoegen"]
```

| Geval | MQTT-afleveringen |
| --- | --- |
| A | `X X` |
| B | `X Y X` |
| C | `Y X Y Z Y` |

Open practicum 1 in het offline lab. Voorspel elk resultaat voor de controle en noteer de gebruikte regel.

## 2. Uitwerking

**A → 1 · B → 2 · C → 3**

In B leveren drie berichten twee gebeurtenissen. De tweede X voegt geen rij toe. In C voegt Z ondanks de herhalingen van Y een meting toe.

## 3. Verdieping

Herhaal het GPS-bericht zonder het opnieuw op te bouwen. Leg uit waarom een andere tijd geen identieke herhaling is.

[Een positie en een temperatuur publiceren](12-events.md)

---

← [Workshop · Beslissen over dienstherstel](22-recovery.md) · [ArchiDEAL](README.md) · [Practicum 2 · Een conflict herkennen](31-revisions.md) →
