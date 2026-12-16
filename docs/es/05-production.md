# Preparar una decisión de puesta en servicio

[IoARR](README.md) · [Français](../fr/05-production.md) · [English](../en/05-production.md) · [Deutsch](../de/05-production.md) · [Nederlands](../nl/05-production.md) · **Español** · [Português](../pt/05-production.md)

**C** · Revisas una versión para una sola organización. Comprueba que Kubernetes abarque al menos tres zonas y que los servicios de datos externos sigan disponibles si se produce un fallo. Al terminar, anota qué pruebas faltan. El despliegue en producción requiere una autorización aparte.

```mermaid
flowchart LR
  O["Operador"] --> T[Ingress TLS]
  T --> X[oauth2-proxy]
  X <--> I[OIDC]
  X --> G[APISIX]
  G --> S["Servicios privados"]
  S --> D["PostgreSQL · Kafka · MQTT · Valkey"]
  G --> E[etcd]
  M["Gestor de secretos"] --> P[External Secrets Operator] --> S
```

## 1. Verifica los límites

- Verifica TLS, emisor, audiencia y grupos OIDC. Prueba por separado anonimato, lectura y administración. Limita el acceso al plano de datos APISIX a oauth2-proxy. Mantén privada la API de administración.
- Kafka · 3 brókeres, RF=3, min ISR=2, SASL_SSL. MQTT · 3 nodos, TLS y ACL por tema. PostgreSQL · `verify-full`, archivo WAL y restauración probada. Valkey y etcd · TLS autenticado.

## 2. Demuestra el origen de las imágenes

Reúne el manifiesto firmado, el paquete Sigstore, los inventarios de software (SBOM), las certificaciones de compilación y los análisis. Verifica los resúmenes de imágenes, commit y política. Para APISIX incluye Wolfi y el módulo SAML recompilado.

Para responsables con las evidencias disponibles. Define `values` con el archivo revisado, `release_dir` con el directorio del manifiesto y `evidence_dir` con las evidencias extraídas.

```bash
make production-verify \
  PRODUCTION_VALUES="$values" \
  PRODUCTION_RELEASE_MANIFEST="$release_dir/release-manifest.json" \
  PRODUCTION_RELEASE_BUNDLE="$release_dir/release-manifest.sigstore.json" \
  PRODUCTION_RELEASE_EVIDENCE_DIR="$evidence_dir"
```

## 3. Decide

Bloquea la puesta en servicio si faltan pruebas, responsables de métricas, aprobación de excepciones o recuperación demostrada. Documenta responsable, versión, pruebas de pérdida de zona y decisión. Los ejercicios excluyen despliegue y reversión.

[Inspeccionar Kubernetes sin desplegar](15-render.md) · [Taller · Decidir cuándo reanudar el servicio](22-recovery.md) · [Copia y recuperación](41-recovery.md)

---

← [Supervisar del navegador a PostgreSQL](04-operations.md) · [IoARR](README.md) · [Usar la consola del operador](06-interface.md) →
