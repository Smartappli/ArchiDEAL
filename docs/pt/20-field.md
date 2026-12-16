# Workshop · Validar uma estação de campo

[IoARR](README.md) · [Français](../fr/20-field.md) · [English](../en/20-field.md) · [Deutsch](../de/20-field.md) · [Nederlands](../nl/20-field.md) · [Español](../es/20-field.md) · **Português**

**A · 60 min** — Acabaram de instalar a B17 no terreno. Após uma falha de ligação, a estação volta a enviar a posição GPS. Antes de a equipa de investigação usar os dados, mostrem-lhe como verificar se a posição foi contabilizada duas vezes.

## Preparação · 10 min

Em pares, iniciem A e anotem commit, porta e hora UTC. Uma pessoa publica e a outra prevê e confirma os resultados.

## Experiência · 25 min

[Registar um dispositivo sem perder alterações](11-registry.md) · [Publicar uma posição e uma temperatura](12-events.md) · [Exercício 1 · Quantas medições?](30-replay.md) · [Exercício 2 · Diagnosticar um conflito](31-revisions.md)

Criem um dispositivo e simulem um conflito. Publiquem as medições com o identificador do tutorial MQTT. Registem ambos os identificadores separadamente. Registo e ingestão são verificações independentes.

## Revisão por pares · 15 min

Troquem de papéis. Antes de reenviar a posição GPS, estimem quantas linhas esperam encontrar. Comparem os tópicos MQTT e Kafka, as respostas HTTP e o número de linhas. Se a página inicial devolver o código 200, que medição conseguem garantir que ficou guardada?

## Entrega · 10 min

Entreguem uma comparação com três publicações, duas medições e o conflito 412. Retirem a ficha de teste e executem `make down`.

| Critério | Pontos |
| --- | --- |
| Resultado reproduzível com versão e ambiente | 4 |
| Prova verificável sem credenciais | 3 |
| Causa explicada, limites e limpeza | 3 |

---

← [Integrar uma fonte GPS por HTTP](16-http.md) · [IoARR](README.md) · [Workshop · Investigar uma câmara sem dados](21-streaming.md) →
