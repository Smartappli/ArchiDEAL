# Practicum 6 · Een herstelpunt kiezen

[ArchiDEAL](README.md) · [Français](../fr/35-release.md) · [English](../en/35-release.md) · [Deutsch](../de/35-release.md) · **Nederlands** · [Español](../es/35-release.md) · [Português](../pt/35-release.md)

[Interactief lab](../index.html#nl/35-release)

Een storing begint om 10.00 UTC. In elk scenario hebben de laatste geverifieerde kopieën van PostgreSQL, Kafka en etcd dezelfde tijd.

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

Open practicum 6 in het offline lab. Voorspel elk resultaat voor de controle en noteer de gebruikte regel.

## 2. Uitwerking

**A → 3 · B → 1 · C → 0**

De verschillen zijn 4, 18 en 61 minuten. In B haalt alleen etcd het RPO. Meld in C alle drie de overschrijdingen.

## 3. Verdieping

Leg uit waarom een recente kopie nog moet worden hersteld en gecontroleerd vóór schrijven weer mag.

[Back-up en herstel](41-recovery.md)

---

← [Practicum 5 · Actualiteit meten](34-lag.md) · [ArchiDEAL](README.md) · [Instellingen, versies en opdrachten](40-config.md) →
