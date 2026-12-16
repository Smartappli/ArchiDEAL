# Een productiebesluit voorbereiden

[IoARR](README.md) · [Français](../fr/05-production.md) · [English](../en/05-production.md) · [Deutsch](../de/05-production.md) · **Nederlands** · [Español](../es/05-production.md) · [Português](../pt/05-production.md)

**C** · U beoordeelt een versie voor één organisatie. Controleer of Kubernetes minstens drie zones bestrijkt en of de externe datadiensten bij een storing beschikbaar blijven. Noteer na afloop welke bewijzen nog ontbreken. Voor de uitrol naar productie is aparte toestemming nodig.

```mermaid
flowchart LR
  O["Beheerder"] --> T[Ingress TLS]
  T --> X[oauth2-proxy]
  X <--> I[OIDC]
  X --> G[APISIX]
  G --> S["Privédiensten"]
  S --> D["PostgreSQL · Kafka · MQTT · Valkey"]
  G --> E[etcd]
  M["Geheimenbeheer"] --> P[External Secrets Operator] --> S
```

## 1. Controleer de grenzen

- Controleer TLS, uitgever, doelgroep en OIDC-groepen. Test anonieme toegang, lezen en beheer apart. Laat alleen oauth2-proxy toe tot het APISIX-datavlak. Houd de Admin API privé.
- Kafka · 3 brokers, RF=3, min ISR=2, SASL_SSL. MQTT · 3 knooppunten, TLS en ACL’s per topic. PostgreSQL · `verify-full`, WAL-archief en getest herstel. Valkey en etcd · geauthenticeerde TLS.

## 2. Bewijs de herkomst van images

Verzamel ondertekend manifest, Sigstore-bundel, softwarelijsten (SBOM), buildbewijzen en scanrapporten. Controleer image-digests, commit en beleidshash. Neem voor APISIX ook Wolfi en de opnieuw gebouwde SAML-module mee.

Voor de releasebeheerder met bewijsstukken. Laat `values` naar het gecontroleerde bestand wijzen, `release_dir` naar de manifestmap en `evidence_dir` naar de uitgepakte bewijzen.

```bash
make production-verify \
  PRODUCTION_VALUES="$values" \
  PRODUCTION_RELEASE_MANIFEST="$release_dir/release-manifest.json" \
  PRODUCTION_RELEASE_BUNDLE="$release_dir/release-manifest.sigstore.json" \
  PRODUCTION_RELEASE_EVIDENCE_DIR="$evidence_dir"
```

## 3. Beslis

Blokkeer de vrijgave bij ontbrekend bewijs, indicatoren zonder eigenaar, niet-goedgekeurde leveranciersuitzonderingen of onbewezen herstel. Leg beslisser, versie, zone-uitvaltests en besluit vast. Uitrol en terugdraaien vallen buiten de oefeningen.

[Kubernetes onderzoeken zonder uitrol](15-render.md) · [Workshop · Beslissen over dienstherstel](22-recovery.md) · [Back-up en herstel](41-recovery.md)

---

← [Bewaking van browser tot PostgreSQL](04-operations.md) · [IoARR](README.md) · [De beheerconsole gebruiken](06-interface.md) →
