# Workshop · Investigar uma câmara sem dados

[IoARR](README.md) · [Français](../fr/21-streaming.md) · [English](../en/21-streaming.md) · [Deutsch](../de/21-streaming.md) · [Nederlands](../nl/21-streaming.md) · [Español](../es/21-streaming.md) · **Português**

**B · 60 min** — As temperaturas da B17 continuam a chegar, mas falta o último vídeo. Um colega suspeita de um problema no RustFS. A mensagem da câmara permite saber se a gravação chegou ao armazenamento?

## Preparação · 10 min

Distribuam ingestão, processamento e armazenamento. Preparem B antes e desenhem os dois percursos.

## Experiência · 25 min

[Recuperar uma versão anterior de um objeto](13-rustfs.md) · [Acompanhar uma tarefa Flink até ao armazenamento](14-stream.md) · [Exercício 3 · Recuperar uma versão](32-storage.md) · [Exercício 5 · Medir a atualidade dos dados](34-lag.md)

Executem o teste Flink. Anotem campos em falta em `dlq.events`, o `source_event_id` do sensor e o caminho do último checkpoint. Verifiquem as quatro séries `UP`.

## Revisão por pares · 15 min

Faltam os campos `bucket`, `format` e `object_key` na mensagem rejeitada. Peçam à equipa de origem que os preencha e à equipa de armazenamento que leia esse objeto. O que demonstra essa leitura que um ponto de controlo concluído pelo Flink não garante?

## Entrega · 10 min

Entreguem uma cronologia e um exemplo de metadados para o produtor corrigir. Guardem a rejeição e parem B.

| Critério | Pontos |
| --- | --- |
| Resultado reproduzível com versão e ambiente | 4 |
| Prova verificável sem credenciais | 3 |
| Causa explicada, limites e limpeza | 3 |

---

← [Workshop · Validar uma estação de campo](20-field.md) · [IoARR](README.md) · [Workshop · Decidir quando retomar o serviço](22-recovery.md) →
