# Workshop · Investigar uma câmara sem dados

[ArchiDEAL](README.md) · [Français](../fr/21-streaming.md) · [English](../en/21-streaming.md) · [Deutsch](../de/21-streaming.md) · [Nederlands](../nl/21-streaming.md) · [Español](../es/21-streaming.md) · **Português**

**B · 60 min** — Os sensores funcionam mas a câmara não produz vídeo útil. Distingam um erro de contrato de uma falha de armazenamento.

## Preparação · 10 min

Distribuam ingestão, processamento e armazenamento. Preparem B antes e desenhem os dois percursos.

## Experiência · 25 min

[Recuperar uma versão anterior de um objeto](13-rustfs.md) · [Acompanhar uma tarefa Flink até ao armazenamento](14-stream.md) · [Exercício 3 · Recuperar uma versão](32-storage.md) · [Exercício 5 · Medir a atualidade dos dados](34-lag.md)

Executem o teste Flink. Anotem campos em falta em `dlq.events`, o `source_event_id` do sensor e o caminho do último checkpoint. Verifiquem as quatro séries `UP`.

## Revisão por pares · 15 min

Faltam `bucket`, `format` e `object_key`, entre outros. Peçam provas de escrita. Uma leitura S3 e um checkpoint concluído são sinais distintos.

## Entrega · 10 min

Entreguem uma cronologia e um exemplo de metadados para o produtor corrigir. Guardem a rejeição e parem B.

| Critério | Pontos |
| --- | --- |
| Resultado reproduzível com versão e ambiente | 4 |
| Prova verificável sem credenciais | 3 |
| Causa explicada, limites e limpeza | 3 |

---

← [Workshop · Validar uma estação de campo](20-field.md) · [ArchiDEAL](README.md) · [Workshop · Decidir quando retomar o serviço](22-recovery.md) →
