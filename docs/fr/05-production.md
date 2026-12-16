# Préparer une décision de mise en service

[ArchiDEAL](README.md) · **Français** · [English](../en/05-production.md) · [Deutsch](../de/05-production.md) · [Nederlands](../nl/05-production.md) · [Español](../es/05-production.md) · [Português](../pt/05-production.md)

**C** · La cible Kubernetes est réservée aux opérateurs d’une seule organisation. Elle requiert au moins trois zones et des services de données externes hautement disponibles. Aucun environnement réel n’est déclaré prêt par ce guide.

```mermaid
flowchart LR
  O["Opérateur"] --> T[Ingress TLS]
  T --> X[oauth2-proxy]
  X <--> I[OIDC]
  X --> G[APISIX]
  G --> S["Services privés"]
  S --> D["PostgreSQL · Kafka · MQTT · Valkey"]
  G --> E[etcd]
  M["Gestionnaire de secrets"] --> P[External Secrets Operator] --> S
```

## 1. Contrôler les frontières

- Vérifiez TLS, émetteur, audience et groupes OIDC. Testez séparément accès anonyme, lecture et administration. Limitez l’accès au plan de données APISIX à oauth2-proxy. Conservez l’API Admin privée.
- Kafka · 3 brokers, RF=3, min ISR=2, SASL_SSL. MQTT · 3 nœuds, TLS et ACL par sujet. PostgreSQL · `verify-full`, archivage WAL et restauration testée. Valkey et etcd · TLS authentifié.

## 2. Prouver l’origine des images

Rassemblez le manifeste signé, son bundle Sigstore, les inventaires logiciels (SBOM), les attestations de construction et les rapports d’analyse. Contrôlez les empreintes des images, du commit et de la politique. Pour APISIX, vérifiez aussi la base Wolfi et le module SAML recompilé.

Réservé au responsable de version disposant des preuves. Définissez `values` avec le chemin du fichier validé, `release_dir` avec le dossier du manifeste et `evidence_dir` avec les preuves extraites.

```bash
make production-verify \
  PRODUCTION_VALUES="$values" \
  PRODUCTION_RELEASE_MANIFEST="$release_dir/release-manifest.json" \
  PRODUCTION_RELEASE_BUNDLE="$release_dir/release-manifest.sigstore.json" \
  PRODUCTION_RELEASE_EVIDENCE_DIR="$evidence_dir"
```

## 3. Décider

Bloquez la mise en service en cas de preuve absente, d’indicateur sans responsable, d’exception fournisseur non acceptée ou de restauration non démontrée. Consignez l’autorité, la version, les tests de perte de zone et la décision. Les commandes de déploiement et de retour arrière sont exclues des exercices.

[Examiner Kubernetes sans rien déployer](15-render.md) · [Atelier · Décider de la reprise après une panne](22-recovery.md) · [Sauvegarde et reprise](41-recovery.md)

---

← [Superviser du navigateur à PostgreSQL](04-operations.md) · [ArchiDEAL](README.md) · [Utiliser la console opérateur](06-interface.md) →
