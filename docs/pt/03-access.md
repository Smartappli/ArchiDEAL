# Acesso, rotas e isolamento

[IoARR](README.md) · [Français](../fr/03-access.md) · [English](../en/03-access.md) · [Deutsch](../de/03-access.md) · [Nederlands](../nl/03-access.md) · [Español](../es/03-access.md) · **Português**

A página inicial abre. Será que também consegue consultar as medições? Envie os sete pedidos seguintes sem iniciar sessão. A última resposta permite verificar se o serviço protege os dados.

## Seguir um pedido do navegador

Execute os blocos após o passo 3 no terminal com `base`. Compare as rotas de estado com a coleção protegida.

```bash
for path in / /ioarrhost/api/gateway/health/ready/ /ioarriot/healthz \
  /ioarrdata/core/health/ready/ /ioarrdata/gps/health/ready/ \
  /ioarrdata/sensor/health/ready/; do
  curl -sS -o /dev/null -w "%{http_code} $path\n" "$base$path"
done
```

```bash
curl -sS -o /dev/null -w '%{http_code}\n' "$base/ioarrdata/sensor/api/wildfi/sensor/"
```

Espere seis respostas `200` e depois `403` no ambiente compacto. O APISIX remove o prefixo do módulo. Assim `/ioarriot/healthz` passa a `/healthz`. O protocolo original segue em `X-Forwarded-Proto`.

```bash
docker compose config --services
docker compose config --networks
docker compose port apisix 9080
```

| Rede local | Função | Exemplos |
| --- | --- | --- |
| `edge` | Entrada web | APISIX, IoARRInterface |
| `api` | Pedidos internos | APISIX, IoARRData |
| `event` | Transporte de eventos | Kafka, IoARRIoT |
| `ingest` | Ingestão MQTT | VerneMQ, IoARRIoT |
| `data` | Persistência | IoARRData, PostgreSQL |
| `host` | Controlo de módulos | IoARRHost, NATS, Valkey, etcd |

## Publicação de rotas

O `apisix-bootstrap` instala as rotas iniciais em modo tradicional com etcd. O IoARRHost pode publicar rotas `module-` sem sobreposições. Mesmo com um destino idêntico, as rotas reservadas continuam protegidas. A revogação dinâmica está indisponível. Evite publicações irreversíveis em ambientes partilhados.

[Primeira sessão local](10-start.md) · [Preparar uma decisão de entrada em serviço](05-production.md)

---

← [Identidade, validação e persistência](02-contracts.md) · [IoARR](README.md) · [Monitorizar do navegador ao PostgreSQL](04-operations.md) →
