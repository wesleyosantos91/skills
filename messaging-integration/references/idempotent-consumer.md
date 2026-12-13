# Consumidor idempotente

Mensagens podem chegar mais de uma vez. O consumidor precisa produzir o efeito **uma vez** mesmo com reentrega.

## Antipadrões

**Marcar antes de executar** (perde a mensagem se a ação falhar: a reentrega é descartada como duplicata):

```java
// ERRADO
table.putItem(processed(eventId), "attribute_not_exists(eventId)");
action.run();   // se lançar exceção, o eventId já está marcado
```

**Verificar e depois agir sem atomicidade** (duas instâncias passam pela verificação ao mesmo tempo):

```go
// ERRADO
if exists(eventID) { return nil }
handle(event)
mark(eventID)   // se handle falhar depois de efeitos parciais, ou se duas réplicas correrem juntas
```

## Padrão 1 — Inbox na mesma transação (preferido com banco relacional)

```java
@Transactional
public void handle(OrderEvent event) {
    // PK em event_id: ON CONFLICT DO NOTHING devolve 0 linhas para a duplicata, sem abortar a transação
    int inserted = jdbc.update(
        "INSERT INTO inbox(event_id, received_at) VALUES (?, now()) ON CONFLICT DO NOTHING",
        event.eventId());
    if (inserted == 0) {
        return; // duplicata: efeito já foi aplicado e commitado
    }
    orderService.apply(event); // mesmo commit da linha da inbox
}
```

O ACK ou commit de offset acontece depois do commit dessa transação. Se o processo cair entre o commit e o ACK, a reentrega encontra a linha e não repete o efeito.

## Padrão 2 — Estado com expiração (efeito fora do banco transacional)

Quando o efeito é uma chamada externa ou outro armazenamento:

1. Grave `eventId` com status `IN_PROGRESS` e expiração, condicionalmente (falha se já existir `COMPLETED` ou `IN_PROGRESS` válido).
2. Execute o efeito, de preferência ele mesmo idempotente (por exemplo, com chave de idempotência no serviço chamado).
3. Atualize para `COMPLETED`. Em falha, remova o registro ou deixe expirar para permitir nova tentativa.

Em Python com AWS Lambda, `aws_lambda_powertools.utilities.idempotency` implementa esse ciclo (registro em andamento, conclusão e expiração) sobre DynamoDB.

## Padrão 3 — Efeito naturalmente idempotente

Operações como "definir status = PAGO onde id = X" ou UPSERT com versão podem dispensar registro de `eventId`, desde que a reentrega de um evento antigo não sobrescreva um estado mais novo (compare versão ou timestamp).

## Testes obrigatórios

- Mesma mensagem entregue duas vezes → um efeito.
- Falha durante o efeito → nova entrega aplica o efeito.
- Falha depois do commit e antes do ACK → reentrega não duplica.
- Duas réplicas consumindo a mesma mensagem ao mesmo tempo → um efeito.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Semântica de entrega do Kafka (at-least-once, commit de offset) | https://kafka.apache.org/documentation/#semantics |
| Reentrega e visibility timeout no SQS | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html |
| Idempotência em Lambda (Powertools) | https://docs.powertools.aws.dev/lambda/python/latest/utilities/idempotency/ |
| `ON CONFLICT` | https://www.postgresql.org/docs/current/sql-insert.html |
