# Practicum 6 · Een herstelpunt kiezen

[IoARR](README.md) · [Français](../fr/35-release.md) · [English](../en/35-release.md) · [Deutsch](../de/35-release.md) · **Nederlands** · [Español](../es/35-release.md) · [Português](../pt/35-release.md)

[Interactief lab](../index.html#nl/35-release)

De locatie valt om 10.00 uur UTC uit. In elk geval hebt u drie gecontroleerde back-ups, één voor PostgreSQL, één voor Kafka en één voor etcd. Voor alle drie geldt het tijdstip in die rij.

## 1. Proef

Hoeveel diensten halen het RPO? PostgreSQL en Kafka staan 5 minuten toe, etcd 60.

```mermaid
flowchart LR
  C["Geverifieerde kopie"] --> G
  G["Verschil vergelijken met RPO"] --> F["10:00 UTC"]
```

| Geval | Laatste kopie UTC |
| --- | --- |
| A | `09:56` |
| B | `09:42` |
| C | `08:59` |

Bereken per rij het tijdsverschil in minuten. Vergelijk het met de grens per dienst en tel hoeveel diensten hun doel halen.

## 2. Uitwerking

**A → 3 · B → 1 · C → 0**

Om 09.56 uur is het verschil 4 minuten en halen alle drie de diensten hun doel. Om 09.42 uur is het verschil 18 minuten. Alleen etcd blijft binnen de grens. Om 08.59 uur loopt het verschil op tot 61 minuten. Meld de overschrijding voor alle drie de diensten.

## 3. Verdieping

Leg uit waarom een recente kopie nog moet worden hersteld en gecontroleerd vóór schrijven weer mag.

[Back-up en herstel](41-recovery.md)

---

← [Practicum 5 · Actualiteit meten](34-lag.md) · [IoARR](README.md) · [Instellingen, versies en opdrachten](40-config.md) →
