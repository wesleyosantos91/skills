# Micronaut

Documentação oficial: https://docs.micronaut.io/latest/guide/

## Princípios

- Injeção e AOP resolvidas em compilação (annotation processors): sem reflexão em runtime; confira que os processadores estão no build.
- `@Singleton` para serviços; injeção por construtor.

## Controller

```java
@Controller("/api/v1/orders")
class OrderController {
    private final OrderService service;

    OrderController(OrderService service) { this.service = service; }

    @Post
    @ExecuteOn(TaskExecutors.BLOCKING)       // código bloqueante fora do event loop
    HttpResponse<OrderResponse> create(@Valid @Body CreateOrderRequest request) {
        var order = service.create(request);
        return HttpResponse.created(order, URI.create("/api/v1/orders/" + order.id()));
    }
}
```

Sem `@ExecuteOn(TaskExecutors.BLOCKING)` (ou `VIRTUAL`), JDBC e chamadas síncronas bloqueiam o event loop do Netty.

## Cliente HTTP declarativo

```java
@Client(id = "payment-api")
interface PaymentClient {
    @Post("/payments")
    PaymentResult charge(@Body PaymentRequest request);
}
```

```yaml
# application.yml
micronaut:
  http:
    services:
      payment-api:
        url: https://payment.example.com
        connect-timeout: 5s
        read-timeout: 10s
```

## Persistência

Micronaut Data JDBC (`@JdbcRepository(dialect = Dialect.POSTGRES)`) gera as consultas em compilação; `@Transactional` no serviço; migrações com `micronaut-flyway`.

## Configuração

`@ConfigurationProperties("app.payment")` em record ou interface; `@Requires` para beans condicionais por ambiente ou propriedade.

## Resiliência

`@Retryable(attempts = "3", delay = "200ms", multiplier = "2")` e `@CircuitBreaker` do próprio Micronaut; retry só para erro transitório.

## Testes

`@MicronautTest` com Test Resources (contêineres automáticos) e o cliente HTTP declarativo para testar a API.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Guia do framework | https://docs.micronaut.io/latest/guide/ |
| Micronaut Data | https://micronaut-projects.github.io/micronaut-data/latest/guide/ |
