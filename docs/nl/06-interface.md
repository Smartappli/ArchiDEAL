# De beheerconsole gebruiken

[IoARR](README.md) · [Français](../fr/06-interface.md) · [English](../en/06-interface.md) · [Deutsch](../de/06-interface.md) · **Nederlands** · [Español](../es/06-interface.md) · [Português](../pt/06-interface.md)

Open de startpagina van omgeving A en kies een module in de zijbalk. Wilt u een collega hetzelfde scherm laten zien? Behoud dan het adres van de site en vervang het deel na `#` door het gewenste pad.

| Lokaal adres | Probeer dit |
| --- | --- |
| `/#/modules/ioarriot/devices` | Zoek een apparaat op ID en vergelijk de revisie. |
| `/#/modules/ioarrhost/deployments` | Vergelijk gevraagde versie met waargenomen toestand. |
| `/#/modules/ioarrdata/datasets` | Zoek de catalogus en controleer de accountrechten. |

## Oefening met twee tabbladen

1. Registreer een teststation in IoARRIoT. Open de fiche in twee tabbladen. Wijzig en bewaar de status in het eerste.

2. Wijzig in het tweede tabblad de naam zonder herladen. Vergelijk een revisieconflict met het API-voorbeeld. Herlaad voordat u alleen dit station intrekt.

## IoARRHost interpreteren

Versiemetadata vormen een onveranderlijke referentie. Uitrol is een aparte asynchrone bewerking waarvoor een runtime nodig is. Vergelijk na afloop de gewenste en waargenomen toestand. Logs zijn begrensde momentopnamen. Gebruik logische verwijzingen naar geheimen. Houd de waarden buiten de browser.

[Een apparaat registreren zonder wijzigingen te verliezen](11-registry.md) · [Toegang, routes en isolatie](03-access.md)

---

← [Een productiebesluit voorbereiden](05-production.md) · [IoARR](README.md) · [Eerste lokale sessie](10-start.md) →
