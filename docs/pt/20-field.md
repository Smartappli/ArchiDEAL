# Workshop · Validar uma estação de campo

[ArchiDEAL](README.md) · [Français](../fr/20-field.md) · [English](../en/20-field.md) · [Deutsch](../de/20-field.md) · [Nederlands](../nl/20-field.md) · [Español](../es/20-field.md) · **Português**

**A · 60 min** — Uma técnica instala B17. Um analista deve distinguir duas entregas da mesma medição.

## Preparação · 10 min

Em pares, iniciem A e anotem commit, porta e hora UTC. Uma pessoa publica e a outra prevê e confirma os resultados.

## Experiência · 25 min

[Registar um dispositivo sem perder alterações](11-registry.md) · [Publicar uma posição e uma temperatura](12-events.md) · [Exercício 1 · Quantas medições?](30-replay.md) · [Exercício 2 · Diagnosticar um conflito](31-revisions.md)

Criem um dispositivo e simulem um conflito. Publiquem as medições com o identificador do tutorial MQTT. Registem ambos os identificadores separadamente. Registo e ingestão são verificações independentes.

## Revisão por pares · 15 min

Troquem de papéis. Repitam o GPS e comparem tópicos MQTT e Kafka, respostas HTTP e linhas. Expliquem por que HTTP 200 na página inicial é insuficiente.

## Entrega · 10 min

Entreguem uma comparação com três publicações, duas medições e o conflito 412. Retirem a ficha de teste e executem `make down`.

| Critério | Pontos |
| --- | --- |
| Resultado reproduzível com versão e ambiente | 4 |
| Prova verificável sem credenciais | 3 |
| Causa explicada, limites e limpeza | 3 |

---

← [Integrar uma fonte GPS por HTTP](16-http.md) · [ArchiDEAL](README.md) · [Workshop · Investigar uma câmara sem dados](21-streaming.md) →
