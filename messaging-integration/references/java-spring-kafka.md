# Kafka com Spring for Apache Kafka (Java)

## Consumidor

```java
@KafkaListener(topics = "orders", groupId = "order-processor")
public void consume(ConsumerRecord<String, OrderEvent> record, Acknowledgment ack) {
    orderHandler.handle(record.value()); // transação + inbox (idempotent-consumer.md)
    ack.acknowledge();                   // só depois do commit do efeito
}
```

Com `AckMode.MANUAL` (ou `MANUAL_IMMEDIATE`), o offset só é confirmado após `acknowledge()`. Uma exceção não confirma o offset e aciona o error handler.

## Erros, retry e DLT

```java
@Bean
DefaultErrorHandler errorHandler(KafkaTemplate<Object, Object> template) {
    var recoverer = new DeadLetterPublishingRecoverer(template); // publica em <topic>-dlt por padrão
    var backoff = new ExponentialBackOffWithMaxRetries(4);
    backoff.setInitialInterval(500);
    backoff.setMultiplier(2.0);
    backoff.setMaxInterval(10_000);
    var handler = new DefaultErrorHandler(recoverer, backoff);
    handler.addNotRetryableExceptions(DeserializationException.class, ValidationException.class);
    return handler;
}
```

- Erros não retentáveis (desserialização, validação) vão direto para a DLT.
- Para desserialização, use `ErrorHandlingDeserializer` envolvendo o deserializer real; sem ele, um registro inválido pode travar a partição.
- Retry não bloqueante com tópicos de retry (`@RetryableTopic`) quando a ordem por partição não importa e o atraso é longo.
- Confira nomes e padrões de API na documentação da versão do Spring Kafka em uso.

## Produtor

- `acks=all` e `enable.idempotence=true` (padrão nas versões recentes do cliente) para não duplicar por retry do produtor.
- Chave = identificador da entidade quando a ordem por entidade importa.
- Publicação a partir de transação de banco: Outbox, não `kafkaTemplate.send` dentro do `@Transactional`.
- Transações Kafka (`transactional.id`) só resolvem leitura-processamento-escrita **dentro** do Kafka; não tornam banco e Kafka atômicos.

## Schema

Com Avro e Schema Registry: defina a subject naming strategy, a compatibilidade (por exemplo, `BACKWARD_TRANSITIVE`) e verifique a compatibilidade antes de registrar. Desabilite o auto-registro de schemas pelo produtor. Consulta de compatibilidade no registry: `POST /compatibility/subjects/{subject}/versions` (https://docs.confluent.io/platform/current/schema-registry/develop/api.html).

## Testes

Testcontainers com Kafka real (e Schema Registry, se houver). Cenários: duplicata, falha antes do ACK, registro inválido indo para a DLT, broker pausado e retomado.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Listener, ack modes, error handler, DLT, `@RetryableTopic` | https://docs.spring.io/spring-kafka/reference/ |
| Configurações de produtor e consumidor | https://kafka.apache.org/documentation/#configuration |
| Schema Registry e serializers | https://docs.confluent.io/platform/current/schema-registry/ |
