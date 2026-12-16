# Bedienkonsole verwenden

[ArchiDEAL](README.md) · [Français](../fr/06-interface.md) · [English](../en/06-interface.md) · **Deutsch** · [Nederlands](../nl/06-interface.md) · [Español](../es/06-interface.md) · [Português](../pt/06-interface.md)

Öffnen Sie nach dem Start von A die Startseite und wählen Sie ein Modul in der Seitenleiste. Ändern Sie nur den Teil nach `#`, um direkt einen Bereich zu öffnen.

| Lokale Adresse | Aufgabe |
| --- | --- |
| `/#/modules/dealiot/devices` | Gerät per ID suchen und Revision vergleichen. |
| `/#/modules/dealhost/deployments` | Angeforderte Version mit Istzustand vergleichen. |
| `/#/modules/dealdata/datasets` | Katalog finden und Kontozugriff prüfen. |

## Übung mit zwei Tabs

1. Registrieren Sie eine Teststation in DEALIoT. Öffnen Sie den Eintrag in zwei Tabs. Ändern und speichern Sie den Status im ersten Tab.

2. Ändern Sie im zweiten Tab den Namen ohne Neuladen. Vergleichen Sie einen Versionskonflikt mit dem API-Beispiel. Laden Sie vor der Stilllegung nur dieser Teststation neu.

## DEALHost verstehen

Versionsmetadaten ergeben eine unveränderliche Referenz. Die Bereitstellung ist ein separater asynchroner Vorgang mit konfigurierter Laufzeitumgebung. Warten Sie auf den Endzustand und vergleichen Sie Soll und Ist. Protokolle sind begrenzte Auszüge. Verwenden Sie logische Geheimnisreferenzen. Geheimwerte bleiben außerhalb des Browsers.

[Gerät ohne Änderungsverlust registrieren](11-registry.md) · [Zugriff, Routen und Isolation](03-access.md)

---

← [Produktionsfreigabe vorbereiten](05-production.md) · [ArchiDEAL](README.md) · [Erster lokaler Start](10-start.md) →
