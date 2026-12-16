# Practicum 1 · Hoeveel metingen?

[IoARR](README.md) · [Français](../fr/30-replay.md) · [English](../en/30-replay.md) · [Deutsch](../de/30-replay.md) · **Nederlands** · [Español](../es/30-replay.md) · [Português](../pt/30-replay.md)

[Interactief lab](../index.html#nl/30-replay)

B17 verliest de verbinding en stuurt enkele metingen opnieuw. Elke letter staat voor één volledige gebeurtenis. Twee keer X betekent twee keer exact dezelfde gegevens. Y en Z zijn elk een andere meting.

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

Streep in elke rij de herhalingen van een letter door.

## 2. Uitwerking

**A → 1 · B → 2 · C → 3**

In A wordt X één keer opgeslagen. In B ontvangt u X, Y en opnieuw X. Dat levert twee rijen op. De vijf berichten in C bevatten drie verschillende metingen, Y, X en Z.

## 3. Verdieping

Herhaal het GPS-bericht zonder het opnieuw op te bouwen. Leg uit waarom een andere tijd geen identieke herhaling is.

[Een positie en een temperatuur publiceren](12-events.md)

---

← [Workshop · Beslissen over dienstherstel](22-recovery.md) · [IoARR](README.md) · [Practicum 2 · Een conflict herkennen](31-revisions.md) →
