# Produktionsfreigabe vorbereiten

[IoARR](README.md) · [Français](../fr/05-production.md) · [English](../en/05-production.md) · **Deutsch** · [Nederlands](../nl/05-production.md) · [Español](../es/05-production.md) · [Português](../pt/05-production.md)

**C** · Sie prüfen eine Version für eine einzelne Organisation. Klären Sie, ob Kubernetes mindestens drei Zonen abdeckt und die externen Datendienste bei einem Ausfall verfügbar bleiben. Halten Sie nach der Prüfung fest, welche Nachweise noch fehlen. Für den produktiven Einsatz ist eine eigene Freigabe erforderlich.

```mermaid
flowchart LR
  O["Bediener"] --> T[Ingress TLS]
  T --> X[oauth2-proxy]
  X <--> I[OIDC]
  X --> G[APISIX]
  G --> S["Private Dienste"]
  S --> D["PostgreSQL · Kafka · MQTT · Valkey"]
  G --> E[etcd]
  M["Secret-Manager"] --> P[External Secrets Operator] --> S
```

## 1. Grenzen prüfen

- Prüfen Sie TLS, Aussteller, Zielgruppe und OIDC-Gruppen. Testen Sie anonymen Zugriff, Lesen und Verwaltung getrennt. Nur oauth2-proxy darf die APISIX-Datenebene erreichen. Halten Sie die Admin-API privat.
- Kafka · 3 Broker, RF=3, min ISR=2, SASL_SSL. MQTT · 3 Knoten, TLS und Topic-ACLs. PostgreSQL · `verify-full`, WAL-Archiv und geprüfte Wiederherstellung. Valkey und etcd · authentifiziertes TLS.

## 2. Image-Herkunft belegen

Sammeln Sie signiertes Manifest, Sigstore-Bundle, Softwarestücklisten (SBOM), Build-Nachweise und Scanberichte. Prüfen Sie Image-Digests, Commit und Richtlinien-Hash. Bei APISIX gehören Wolfi und das neu kompilierte SAML-Modul dazu.

Für Verantwortliche mit Nachweisen. Setzen Sie `values` auf die geprüfte Datei, `release_dir` auf den Manifestordner und `evidence_dir` auf die entpackten Nachweise.

```bash
make production-verify \
  PRODUCTION_VALUES="$values" \
  PRODUCTION_RELEASE_MANIFEST="$release_dir/release-manifest.json" \
  PRODUCTION_RELEASE_BUNDLE="$release_dir/release-manifest.sigstore.json" \
  PRODUCTION_RELEASE_EVIDENCE_DIR="$evidence_dir"
```

## 3. Entscheiden

Bei fehlenden Nachweisen, ungeklärter Messverantwortung, nicht genehmigter Lieferantenausnahme oder unbewiesener Wiederherstellung bleibt die Freigabe gesperrt. Dokumentieren Sie Freigabeinstanz, Version, Zonenausfalltests und Entscheidung. Übungen führen keine Bereitstellung oder Rücknahme aus.

[Kubernetes ohne Bereitstellung prüfen](15-render.md) · [Workshop · Wiederanlauf freigeben](22-recovery.md) · [Sicherung und Wiederherstellung](41-recovery.md)

---

← [Überwachung vom Browser bis PostgreSQL](04-operations.md) · [IoARR](README.md) · [Bedienkonsole verwenden](06-interface.md) →
