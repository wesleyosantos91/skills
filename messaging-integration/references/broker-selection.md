# Escolha de broker e topologia

| Critério | SQS | SNS + SQS | Kafka | EventBridge |
| --- | --- | --- | --- | --- |
| Ponto a ponto | Sim | — | Sim (um consumer group) | — |
| Fan-out (1 → N) | — | Sim, com filter policy por assinatura | Sim (vários consumer groups) | Sim (regras) |
| Ordenação | FIFO, por message group | FIFO (tópico e filas FIFO) | Por partição (chave) | Não garantida |
| Replay | Não | Não | Sim, dentro da retenção | Archive + replay |
| Throughput | Alto | Alto | Muito alto | Moderado (cotas por conta) |
| Operação | Gerenciado, sem custo ocioso | Gerenciado | Brokers (custo fixo) ou serviço gerenciado | Gerenciado, sem custo ocioso |
| Contrato forte | — | — | Schema Registry (Avro, Protobuf) | Schema registry do EventBridge |

Valores de latência, cotas e preço mudam: confirme na documentação oficial na data da decisão.

## Topologias

- **Fila de trabalho:** um produtor, consumidores concorrentes (SQS, ou Kafka com um consumer group).
- **Fan-out com roteamento:** SNS com filas SQS por interesse e filter policy por atributo da mensagem; cada fila com sua DLQ.
- **Log de eventos:** Kafka com retenção, permitindo novos consumidores reprocessarem o histórico.
- **Roteamento por conteúdo entre contas ou SaaS:** EventBridge.

Mudança de broker ou adoção de um novo é decisão arquitetural: registre em ADR com alternativas e trade-offs.
