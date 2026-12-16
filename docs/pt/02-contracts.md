# Identidade, validação e persistência

[IoARR](README.md) · [Français](../fr/02-contracts.md) · [English](../en/02-contracts.md) · [Deutsch](../de/02-contracts.md) · [Nederlands](../nl/02-contracts.md) · [Español](../es/02-contracts.md) · **Português**

A B17 comunica duas vezes 21,5 °C. O sensor fez duas medições ou a mesma mensagem chegou duas vezes? Compare os identificadores da tabela antes de contar as linhas.

## Identificadores e correlação

| Campo | Exemplo ou tópico | Utilização |
| --- | --- | --- |
| `device_id` | `b17` | Identificar a estação no tópico MQTT |
| `message_id` | `b17-t-72` | Manter na retransmissão |
| `event_id` | `raw.sensor` | Seguir o evento normalizado pela ponte |
| `source_event_id` | `features.events` | Ligar a saída do Flink à origem |

## Da entrega à escrita

```mermaid
sequenceDiagram
    participant M as MQTT
    participant B as IoARRIoT
    participant K as Kafka
    participant C as IoARRData
    M->>B: PUBLISH QoS 1
    B->>K: raw.gps / raw.sensor
    K-->>B: Confirmação do Kafka
    B-->>M: PUBACK
    K->>C: Evento normalizado
    C->>C: Transação PostgreSQL
    C-->>K: Confirmação do offset
```

A ponte associa `message_id` ao dispositivo e ao tópico. Uma falha após a confirmação do Kafka pode originar nova entrega. O IoARRData verifica primeiro `source + event_id` e depois o hash do conteúdo normalizado. HTTP e Kafka partilham a lógica de escrita.

## Diagnóstico por camada

- `raw.gps` → `/ioarrdata/gps/api/wildfi/gps/` · `latitude`, `longitude`
- `raw.sensor` → `/ioarrdata/sensor/api/wildfi/sensor/` · `sensor_type`, `value`, `unit`
- `dlq.events` → `errors`, `mqtt_topic`, `device_id`

Na fila de rejeições registe os campos em falta e a versão do esquema. Reproduza a falha com dados fictícios. Atribua um novo identificador a cada nova medição. Para o reenvio use a mensagem original.

[Publicar uma posição e uma temperatura](12-events.md) · [Acompanhar uma tarefa Flink até ao armazenamento](14-stream.md)

---

← [Que percurso faz uma medição de temperatura?](01-architecture.md) · [IoARR](README.md) · [Acesso, rotas e isolamento](03-access.md) →
