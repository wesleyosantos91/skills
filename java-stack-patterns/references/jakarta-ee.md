# Jakarta EE e MicroProfile

Documentação oficial: Jakarta EE (https://jakarta.ee/specifications/), MicroProfile (https://microprofile.io/specifications/).

## Princípios

- Programe contra as especificações; recursos específicos do servidor (WildFly, Open Liberty, Payara) só com motivo e isolados.
- Confira a versão da plataforma suportada pelo servidor em uso (por exemplo, Jakarta EE 10 ou 11) antes de usar uma API.

## CDI

- `@ApplicationScoped` para serviços sem estado; `@RequestScoped` para estado por requisição; evite `@Dependent` em beans caros.
- Injeção por construtor com `@Inject`.
- Eventos: `Event<OrderCreated>` com `@Observes`; `@Observes(during = TransactionPhase.AFTER_SUCCESS)` para reagir só depois do commit.

## REST (Jakarta REST)

`@Path`, `@GET`/`@POST`, `@Produces`/`@Consumes`; validação com Jakarta Validation (`@Valid`); `ExceptionMapper<T>` produzindo Problem Details (`application/problem+json`).

## Persistência (Jakarta Persistence)

- `@PersistenceContext EntityManager` em bean CDI ou EJB; transação com `@Transactional` (Jakarta Transactions).
- Consultas com parâmetros nomeados; `JOIN FETCH` ou entity graph para evitar N+1.
- Jakarta Data (EE 11) para repositórios declarativos, se o servidor suportar.

## Mensageria (Jakarta Messaging)

`@MessageDriven` para consumo; a transação do MDB cobre o recebimento e o efeito no banco quando o recurso é XA; sem XA, aplique consumidor idempotente.

## MicroProfile

| Especificação | Uso |
| --- | --- |
| Config | `@ConfigProperty(name = "app.payment.timeout")` com conversão de tipo |
| Fault Tolerance | `@Timeout`, `@Retry`, `@CircuitBreaker`, `@Bulkhead`, `@Fallback` |
| Health | `@Liveness` e `@Readiness` em `HealthCheck` |
| REST Client | Interface com `@RegisterRestClient` |
| Telemetry | OpenTelemetry para traces e métricas |

## Testes

Arquillian ou o modo de teste do servidor (por exemplo, Testcontainers com a imagem do servidor) para integração; regra de negócio em testes unitários sem contêiner.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Especificações e versões da plataforma | https://jakarta.ee/specifications/ |
| MicroProfile | https://microprofile.io/specifications/ |
| Servidores compatíveis por versão | https://jakarta.ee/compatibility/ |
