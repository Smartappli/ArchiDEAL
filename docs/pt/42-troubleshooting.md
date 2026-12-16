# Diagnóstico por sintoma

[IoARR](README.md) · [Français](../fr/42-troubleshooting.md) · [English](../en/42-troubleshooting.md) · [Deutsch](../de/42-troubleshooting.md) · [Nederlands](../nl/42-troubleshooting.md) · [Español](../es/42-troubleshooting.md) · **Português**

Escolha uma medição em falta. Anote o identificador, o ambiente, o serviço e a hora em UTC. Procure o primeiro erro nesse intervalo. Antes de partilhar um excerto do registo, retire os segredos, os cookies e os dados pessoais.

```bash
docker compose config --services
docker compose ps --all
docker compose logs --tail 50 --timestamps apisix mqtt-kafka-bridge
```

| Sintoma | Verificação e ação |
| --- | --- |
| A · `.env already exists` | Guarde o ficheiro. Compare os nomes e execute `make config`. |
| A · `Exited (0)` | Confirme nos registos o sucesso de `apisix-bootstrap` e `kafka-init`. Estas tarefas terminam normalmente. |
| A · `502 / 503` | Reveja serviço de destino, DNS e prefixo. Consulte `docker compose logs --tail 60 apisix`. |
| A · `403` | Identifique a rota e o papel. Uma coleção protegida deve rejeitar leituras anónimas. |
| A · `412` | Releia a revisão, compare e combine manualmente. |
| B · `AccessDenied` | Verifique ambas as chaves RustFS, relógio e anfitrião assinado. Distinga a API 9000 e a consola 9001. |
| B · `completed = 0` | Aguarde os dois TaskManagers. Verifique `rustfs-init`, o bucket e a última exceção. |
| C · `NO-GO` | Registe a prova em falta e o responsável. Volte a verificar a versão assinada. |

## Reproduzir e encerrar

Repita o cenário e compare a mesma medição antes e depois. Guarde commit, resultados e limitações. Uma fila vazia após reiniciar não comprova a entrega.

[Primeira sessão local](10-start.md) · [Acompanhar uma tarefa Flink até ao armazenamento](14-stream.md) · [Monitorizar do navegador ao PostgreSQL](04-operations.md)

---

← [Cópia de segurança e recuperação](41-recovery.md) · [IoARR](README.md) · [Responder aos 25 alertas do Kubernetes](43-alerts.md) →
