# Dépanner par symptôme

[IoARR](README.md) · **Français** · [English](../en/42-troubleshooting.md) · [Deutsch](../de/42-troubleshooting.md) · [Nederlands](../nl/42-troubleshooting.md) · [Español](../es/42-troubleshooting.md) · [Português](../pt/42-troubleshooting.md)

Choisissez une mesure qui manque à l’appel. Notez son identifiant, l’environnement, le service et l’heure en UTC. Cherchez la première erreur sur cette période. Avant de partager un extrait de journal, retirez les secrets, les cookies et les données personnelles.

```bash
docker compose config --services
docker compose ps --all
docker compose logs --tail 50 --timestamps apisix mqtt-kafka-bridge
```

| Symptôme | Vérification et action |
| --- | --- |
| A · `.env already exists` | Gardez le fichier. Comparez les noms des variables et lancez `make config`. |
| A · `Exited (0)` | Pour `apisix-bootstrap` et `kafka-init`, vérifiez la réussite dans les logs. Ces tâches se terminent normalement. |
| A · `502 / 503` | Contrôlez le service amont, sa résolution DNS et le préfixe. Lisez `docker compose logs --tail 60 apisix`. |
| A · `403` | Identifiez la route et le rôle. Une collection protégée doit refuser la lecture anonyme. |
| A · `412` | Relisez la révision, comparez le contenu et fusionnez manuellement. |
| B · `AccessDenied` | Contrôlez les deux clés RustFS, l’heure système et le nom signé. Distinguez l’API 9000 de la console 9001. |
| B · `completed = 0` | Attendez les deux TaskManagers. Vérifiez ensuite `rustfs-init`, la disponibilité du bucket et la dernière exception. |
| C · `NO-GO` | Consignez la preuve manquante et son responsable. Répétez la vérification avec la version signée concernée. |

## Reproduire et clôturer

Rejouez le scénario initial et comparez la même mesure avant et après correction. Conservez l’identifiant du commit, les résultats et les limites des vérifications. Une file vide après redémarrage ne prouve pas une livraison.

[Première visite en local](10-start.md) · [Suivre un traitement Flink jusqu’au stockage](14-stream.md) · [Superviser du navigateur à PostgreSQL](04-operations.md)

---

← [Sauvegarde et reprise](41-recovery.md) · [IoARR](README.md) · [Réagir aux 25 alertes Kubernetes](43-alerts.md) →
