# Quarkus

Documentação oficial: https://quarkus.io/guides/

Versão de referência: Quarkus 4.x (Java 21 mínimo, 25 recomendado). Nomes antigos de propriedades realocadas deixaram de ser aceitos no 4.0: confira o guia de migração (https://github.com/quarkusio/quarkus/wiki/Migration-Guide-4.0).

## Princípios

- Trabalho em tempo de build: evite reflexão dinâmica e descoberta em runtime; em imagem nativa, registre classes para reflexão (`@RegisterForReflection`) quando necessário.
- CDI via ArC: `@ApplicationScoped` como escopo padrão de serviços; injeção por construtor (com construtor único, `@Inject` é opcional).

## REST (Quarkus REST, antes RESTEasy Reactive)

```java
@Path("/api/v1/orders")
@Produces(MediaType.APPLICATION_JSON)
@Consumes(MediaType.APPLICATION_JSON)
public class OrderResource {
    private final OrderService service;

    OrderResource(OrderService service) { this.service = service; }

    @POST
    public Response create(@Valid CreateOrderRequest request, @Context UriInfo uri) {
        var order = service.create(request);
        return Response.created(uri.getAbsolutePathBuilder().path(order.id()).build()).entity(order).build();
    }
}
```

- Método que bloqueia (JDBC, chamada síncrona) roda em worker thread por padrão no Quarkus REST quando o retorno não é reativo; `@RunOnVirtualThread` para Virtual Threads; `@Blocking` / `@NonBlocking` quando precisar forçar.
- Erros: `@ServerExceptionMapper` ou `ExceptionMapper` produzindo Problem Details.

## Persistência

Hibernate ORM com Panache (active record ou repository). Transação com `@Transactional` no serviço. Migrações com a extensão Flyway (`quarkus.flyway.migrate-at-start`).

## Cliente REST e tolerância a falhas

```java
@RegisterRestClient(configKey = "payment-api")
@Path("/payments")
public interface PaymentClient {
    @POST
    @Timeout(value = 2, unit = ChronoUnit.SECONDS)
    @Retry(maxRetries = 2, delay = 200, jitter = 100, retryOn = TransientException.class)
    @CircuitBreaker(requestVolumeThreshold = 20, failureRatio = 0.5, delay = 30, delayUnit = ChronoUnit.SECONDS)
    PaymentResult charge(PaymentRequest request);
}
```

`quarkus.rest-client.payment-api.url` na configuração. Retry só para erro transitório e operação idempotente.

## Configuração

`@ConfigMapping(prefix = "app.payment")` em interface tipada; perfis `%dev`, `%test`, `%prod` no `application.properties`.

## Saúde e observabilidade

SmallRye Health (`@Liveness`, `@Readiness`), Micrometer e OpenTelemetry pelas extensões oficiais.

## Testes

`@QuarkusTest` com Dev Services (contêineres automáticos para banco e broker em teste), `@QuarkusIntegrationTest` contra o artefato empacotado (inclusive nativo).

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Guias por extensão | https://quarkus.io/guides/ |
| Referência de configuração | https://quarkus.io/guides/all-config |
| Guias de migração por versão | https://github.com/quarkusio/quarkus/wiki/Migration-Guides |
