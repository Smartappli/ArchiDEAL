# Sauvegarde et reprise

[IoARR](README.md) · **Français** · [English](../en/41-recovery.md) · [Deutsch](../de/41-recovery.md) · [Nederlands](../nl/41-recovery.md) · [Español](../es/41-recovery.md) · [Português](../pt/41-recovery.md)

Combien de minutes de mesures pourriez-vous perdre ? Combien de temps l’équipe peut-elle attendre avant de reprendre son travail ? La première réponse fixe la perte de données admissible (RPO), la seconde le délai de reprise visé (RTO). Notez les heures en UTC pour comparer votre essai aux objectifs Kubernetes ci-dessous.

| Service | RPO | RTO | Preuve attendue |
| --- | --- | --- | --- |
| PostgreSQL | 5 min | 60 min | Restauration à un instant précis, révisions et retraits vérifiés |
| Kafka | 5 min | 2 h | Partitions, droits et positions des consommateurs |
| MQTT | 15 min | 60 min | Reconnexion et session persistante |
| etcd | 1 h | 30 min | Instantané et inventaire des routes |
| Valkey | 15 min | 30 min | Lecture, écriture et nouvelle session |

## Ordre de restauration isolée

```mermaid
flowchart TD
  A["Geler les écritures"] --> B["DNS · KMS · OIDC"]
  B --> C[PostgreSQL] --> D[Kafka] --> E[MQTT]
  E --> F["Valkey · etcd"] --> G["Contrôleurs Kubernetes"]
  G --> H["Services et routes"]
  H --> I["Valider puis rouvrir progressivement"]
```

1. Isolez la source des écritures pour éviter deux sites actifs. Conservez les copies, positions, inventaires et journaux avant toute modification.

2. Restaurez en environnement isolé. Comparez les identifiants persistés avec les événements rejoués. Contrôlez séparément les routes dynamiques IoARRHost, les sessions et les droits des opérateurs.

3. Avant de rouvrir, testez la lecture et une écriture contrôlée. Documentez la perte réelle et la durée. Répétez la restauration chaque mois et l’exercice régional chaque trimestre.

**B · RustFS** — Copiez les versions, métadonnées et marqueurs de suppression hors de l’hôte. Conservez tous les fichiers référencés par un savepoint Flink. Testez le redémarrage depuis sa copie isolée.

[Atelier · Décider de la reprise après une panne](22-recovery.md) · [TP 6 · Choisir un point de reprise](35-release.md)

---

← [Paramètres, versions et commandes](40-config.md) · [IoARR](README.md) · [Dépanner par symptôme](42-troubleshooting.md) →
