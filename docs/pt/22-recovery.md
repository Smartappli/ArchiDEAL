# Workshop · Decidir quando retomar o serviço

[IoARR](README.md) · [Français](../fr/22-recovery.md) · [English](../en/22-recovery.md) · [Deutsch](../de/22-recovery.md) · [Nederlands](../nl/22-recovery.md) · [Español](../es/22-recovery.md) · **Português**

**C · 60 min** — Às 10 h UTC, a região principal fica indisponível. A equipa quer retomar as escritas. De que provas precisam para dar autorização? Reconstituam o incidente em papel, sem aceder ao cluster.

## Preparação · 10 min

Atribuam responsáveis pelo incidente, pelos dados e pela observação. Cópias verificadas do PostgreSQL às 09:57, Kafka às 09:51 e etcd às 09:20.

## Experiência · 25 min

[Inspecionar o Kubernetes sem implementar](15-render.md) · [Exercício 4 · Calcular um orçamento de erros](33-budget.md) · [Exercício 6 · Escolher um ponto de recuperação](35-release.md) · [Cópia de segurança e recuperação](41-recovery.md)

Calculem a perda potencial por serviço. Desenhem a suspensão das escritas, a recuperação isolada e a reconciliação dos offsets com as linhas guardadas.

## Revisão por pares · 15 min

A pessoa que observa o exercício volta a abrir a consola e comunica um código HTTP 200. Retomariam as escritas? Aguardem. A cópia do Kafka tem nove minutos, quatro acima do limite acordado. Procurem uma cópia mais recente e contem os eventos que ainda faltam.

## Entrega · 10 min

Documentem hora, desvios, verificações pendentes, responsável e próxima revisão.

| Critério | Pontos |
| --- | --- |
| Resultado reproduzível com versão e ambiente | 4 |
| Prova verificável sem credenciais | 3 |
| Causa explicada, limites e limpeza | 3 |

---

← [Workshop · Investigar uma câmara sem dados](21-streaming.md) · [IoARR](README.md) · [Exercício 1 · Quantas medições?](30-replay.md) →
