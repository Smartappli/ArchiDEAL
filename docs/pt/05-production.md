# Preparar uma decisão de entrada em serviço

[IoARR](README.md) · [Français](../fr/05-production.md) · [English](../en/05-production.md) · [Deutsch](../de/05-production.md) · [Nederlands](../nl/05-production.md) · [Español](../es/05-production.md) · **Português**

**C** · Está a avaliar uma versão para uma única organização. Confirme que o Kubernetes abrange pelo menos três zonas e que os serviços de dados externos se mantêm disponíveis em caso de falha. No fim, registe as provas que ainda faltam. A entrada em produção exige uma autorização própria.

```mermaid
flowchart LR
  O["Operador"] --> T[Ingress TLS]
  T --> X[oauth2-proxy]
  X <--> I[OIDC]
  X --> G[APISIX]
  G --> S["Serviços privados"]
  S --> D["PostgreSQL · Kafka · MQTT · Valkey"]
  G --> E[etcd]
  M["Gestor de segredos"] --> P[External Secrets Operator] --> S
```

## 1. Verifique os limites

- Verifique TLS, emissor, audiência e grupos OIDC. Teste separadamente acesso anónimo, leitura e administração. Restrinja o acesso ao plano de dados APISIX ao oauth2-proxy. Mantenha a API de administração privada.
- Kafka · 3 brokers, RF=3, min ISR=2, SASL_SSL. MQTT · 3 nós, TLS e ACL por tópico. PostgreSQL · `verify-full`, arquivo WAL e restauro testado. Valkey e etcd · TLS autenticado.

## 2. Comprove a origem das imagens

Reúna manifesto assinado, pacote Sigstore, inventários de software (SBOM), atestados de compilação e análises. Confirme os hashes das imagens, commit e política. Para APISIX inclua a base Wolfi e o módulo SAML recompilado.

Para responsáveis com as provas disponíveis. Defina `values` com o ficheiro revisto, `release_dir` com a pasta do manifesto e `evidence_dir` com as provas extraídas.

```bash
make production-verify \
  PRODUCTION_VALUES="$values" \
  PRODUCTION_RELEASE_MANIFEST="$release_dir/release-manifest.json" \
  PRODUCTION_RELEASE_BUNDLE="$release_dir/release-manifest.sigstore.json" \
  PRODUCTION_RELEASE_EVIDENCE_DIR="$evidence_dir"
```

## 3. Decida

Bloqueie a entrada em serviço se faltarem provas, responsáveis por métricas, aprovação de exceções ou recuperação demonstrada. Registe responsável, versão, testes de perda de zona e decisão. Os exercícios excluem implementação e reversão.

[Inspecionar o Kubernetes sem implementar](15-render.md) · [Workshop · Decidir quando retomar o serviço](22-recovery.md) · [Cópia de segurança e recuperação](41-recovery.md)

---

← [Monitorizar do navegador ao PostgreSQL](04-operations.md) · [IoARR](README.md) · [Utilizar a consola de operação](06-interface.md) →
