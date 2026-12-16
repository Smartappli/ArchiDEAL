# Parâmetros, versões e comandos

[IoARR](README.md) · [Français](../fr/40-config.md) · [English](../en/40-config.md) · [Deutsch](../de/40-config.md) · [Nederlands](../nl/40-config.md) · [Español](../es/40-config.md) · **Português**

Antes de alterar uma porta ou uma palavra-passe, confirme que ambiente iniciou. O ambiente com os quatro componentes lê o ficheiro `.env` na raiz do repositório. Os exercícios de Flink e RustFS usam outro ficheiro em `components/IoARRIoT`.

## A · `.env`

| Variável | Utilização |
| --- | --- |
| `IOARR_HTTP_PORT` | Porta local do APISIX, por omissão 8080 |
| `IOARR_IMAGE_TAG` | Etiqueta de compilação local |
| `APISIX_ADMIN_KEY` | Inicialização e publicação de rotas |
| `VERNEMQ_DISTRIBUTED_COOKIE`, `VERNEMQ_ADMIN_PASSWORD` | Identidade interna e cliente MQTT de teste |
| `IOARRIOT_REGISTRY_DATABASE_PASSWORD` | Base de dados do registo |
| `CORE_`, `GPS_`, `SENSOR_` | Cada serviço tem os seus `DATABASE_PASSWORD` e `DJANGO_SECRET_KEY` |
| `IOARRDATA_INGEST_TOKEN` | Ingestão HTTP automática |
| `IOARRHOST_API_TOKENS`, `IOARRHOST_ADMIN_API_TOKENS` | Separar serviço e administração |

## B · `components/IoARRIoT/.env`

| Variável | Função |
| --- | --- |
| `RUSTFS_ACCESS_KEY`, `RUSTFS_SECRET_KEY` | Dois valores aleatórios distintos para clientes S3 locais |
| `MQTT_TOPICS`, `WILDFI_TOPIC_PREFIXES` | Subscrições e prefixos de dispositivos |
| `AIRFLOW_FERNET_KEY`, `AIRFLOW_JWT_SECRET` | Cifragem Airflow e assinatura de tokens |
| `ACME_EMAIL`, `STORAGE_BASE_DOMAIN` | TLS do Caddy em `storage.<domain>` |
| `S3_ENDPOINT_URL` | Endereço interno para Airflow e Beam, `http://rustfs:9000` |

## Chaves dos certificados TLS

Os novos certificados usam ECDSA P-384 por predefinição. No Kubernetes, o Ingress solicita ao cert-manager uma chave ECDSA de 384 bits. O Caddy usa `key_type p384` para o acesso ao RustFS. Se faltar a chave ou o certificado, o APISIX gera um certificado de reserva autoassinado com o OpenSSL e a curva `secp384r1`. Ao reiniciar, mantém a chave e o certificado existentes.

## Versões verificáveis

| Ambiente | Software | Ficheiro |
| --- | --- | --- |
| A | Kafka 4.4.0 · VerneMQ 2.2.1 · PostgreSQL 19.0 · Valkey 9.2.2 · NATS 2.15.3 | `compose.yaml` |
| A / C | APISIX 3.21.0 · Wolfi · SAML 0.2.7 | `deploy/apisix-runtime/Dockerfile` |
| B | RustFS 1.0.7 · HAProxy 3.4.9 · Flink 2.2.2 | `components/IoARRIoT/docker-compose.yml` |
| B | PostgreSQL 19.0 · PostGIS 3.7 · TimescaleDB 2.33.0-dev | `components/IoARRIoT/README.md` |

O TimescaleDB é uma versão de desenvolvimento fixada por commit e soma de verificação. Os três nós Patroni partilham a imagem. Teste as extensões com dados de teste antes de decidir a utilização.

## Verificações de contribuição

Em Linux com dependências de teste e Node.js execute as verificações pertinentes. `make test-interface` reinstala as dependências segundo o ficheiro de bloqueio npm.

```bash
python -m unittest discover -s tests -p 'test_*.py'
make test-iot
make test-interface
```

## Executar os testes no Windows com o PowerShell

Abra o PowerShell na raiz do repositório e ative um ambiente virtual com Python 3.14. Se necessário, instale o Git para Windows. Os testes verificam a sintaxe dos scripts com o Git Bash e simulam as respostas do Cosign. Pode executá-los sem um cluster.

```powershell
python -m pip install PyYAML
python -m unittest discover -s tests -q
Push-Location components/IoARRIoT
try {
    python -m unittest discover -s tests/unit -q
    python -m unittest -q tests/integration/test_platform_integration.py tests/deployment/test_deployment_readiness.py tests/test_application_smoke.py
} finally {
    Pop-Location
}
```

Para testar os serviços com o Docker, siga a [primeira sessão](10-start.md).

---

← [Exercício 6 · Escolher um ponto de recuperação](35-release.md) · [IoARR](README.md) · [Cópia de segurança e recuperação](41-recovery.md) →
