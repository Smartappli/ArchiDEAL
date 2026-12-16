# Bedienkonsole verwenden

[IoARR](README.md) · [Français](../fr/06-interface.md) · [English](../en/06-interface.md) · **Deutsch** · [Nederlands](../nl/06-interface.md) · [Español](../es/06-interface.md) · [Português](../pt/06-interface.md)

Öffnen Sie in Umgebung A die Startseite und wählen Sie in der Seitenleiste ein Modul aus. Um dieselbe Ansicht mit jemandem zu teilen, lassen Sie die Adresse der Website stehen und ersetzen Sie den Teil nach `#` durch den gewünschten Pfad.

| Lokale Adresse | Aufgabe |
| --- | --- |
| `/#/modules/ioarriot/devices` | Gerät per ID suchen und Revision vergleichen. |
| `/#/modules/ioarrhost/deployments` | Angeforderte Version mit Istzustand vergleichen. |
| `/#/modules/ioarrdata/datasets` | Katalog finden und Kontozugriff prüfen. |

## Übung mit zwei Tabs

1. Registrieren Sie eine Teststation in IoARRIoT. Öffnen Sie den Eintrag in zwei Tabs. Ändern und speichern Sie den Status im ersten Tab.

2. Ändern Sie im zweiten Tab den Namen ohne Neuladen. Vergleichen Sie einen Versionskonflikt mit dem API-Beispiel. Laden Sie vor der Stilllegung nur dieser Teststation neu.

## IoARRHost verstehen

Versionsmetadaten ergeben eine unveränderliche Referenz. Die Bereitstellung ist ein separater asynchroner Vorgang mit konfigurierter Laufzeitumgebung. Warten Sie auf den Endzustand und vergleichen Sie Soll und Ist. Protokolle sind begrenzte Auszüge. Verwenden Sie logische Geheimnisreferenzen. Geheimwerte bleiben außerhalb des Browsers.

[Gerät ohne Änderungsverlust registrieren](11-registry.md) · [Zugriff, Routen und Isolation](03-access.md)

---

← [Produktionsfreigabe vorbereiten](05-production.md) · [IoARR](README.md) · [Erster lokaler Start](10-start.md) →
