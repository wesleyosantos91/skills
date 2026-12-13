# Otimização por tipo de workload

O ponto de partida é sempre o gargalo medido; esta tabela lista onde costuma estar e o que medir.

| Workload | Gargalos frequentes | O que medir | Cuidados |
| --- | --- | --- | --- |
| REST síncrona (Spring MVC, Quarkus REST bloqueante) | Pool de threads, pool de conexões, dependência lenta | Latência por percentil, threads ocupadas, espera no pool de conexões | Mais threads não resolvem banco saturado |
| REST reativa (WebFlux, Vert.x) | Bloqueio no event loop, backpressure | Avisos de thread bloqueada, latência, CPU | Uma chamada bloqueante derruba o modelo |
| REST com virtual threads | Recurso escasso atrás das threads (conexões), pinning por código nativo | Espera no pool, `jdk.VirtualThreadPinned` | Limite a concorrência com semáforo, não com pool de virtual threads |
| Consumidor Kafka | Processamento por registro, commits, rebalances | Lag por partição, tempo entre `poll()`, rebalances, eventos/s | `max.poll.records` (padrão 500) × tempo por registro deve caber em `max.poll.interval.ms` (padrão 300000 ms), senão o consumidor é considerado falho e o grupo rebalanceia; paralelismo não pode quebrar ordem por chave nem commit de offset |
| Consumidor SQS | Polling, tempo de processamento, deleção | Backlog, idade da mensagem mais antiga, mensagens em voo, receives vazios | `ReceiveMessage` traz até 10 mensagens; long polling até 20 s reduz receives vazios e custo; visibility timeout (padrão 30 s, máximo 12 h) maior que o processamento; idempotência obrigatória |
| Processamento de eventos e batch | Alocação, GC, I/O em lote | Throughput, alocação, tempo total, pausas | Throughput importa mais que pausa: Parallel é candidato a medir |
| CPU-bound | CPU disponível, algoritmo, alocação | Profiler de CPU, throttling | Mais threads que CPUs visíveis pioram |
| I/O-bound | Dependências, pools, timeouts | Tempo de espera por dependência | Virtual threads e clientes assíncronos são candidatos |
| DynamoDB | Throttling, tamanho de item, chamadas por requisição | Erros de throttling e retries, latência do SDK, pool HTTP do SDK | Retries do SDK somam latência |
| PostgreSQL | Consultas, índices, pool de conexões, N+1 | Tempo de consulta, espera no pool, conexões ativas no banco | Pool maior que o banco suporta piora o banco |
| Spring Boot / Quarkus | Startup, memória do contexto, configuração | Tempo até pronto, RSS em repouso e sob carga | Compare com paridade funcional |

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Configurações do consumidor Kafka | https://kafka.apache.org/documentation/#consumerconfigs |
| Spring for Apache Kafka | https://docs.spring.io/spring-kafka/reference/ |
| Long polling e visibility timeout na SQS | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-short-and-long-polling.html e https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html |
| `ReceiveMessage` | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/APIReference/API_ReceiveMessage.html |
