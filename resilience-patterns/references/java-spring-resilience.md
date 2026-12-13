# Resiliência em Java/Spring

Confira nomes de atributos e propriedades na documentação da versão em uso (veja a versão efetiva no build).

## Spring Framework 7: `@Retryable` e `@ConcurrencyLimit`

O Spring Framework 7 traz retry e limite de concorrência nativos (`org.springframework.resilience.annotation`), ativados com `@EnableResilientMethods` numa configuração.

```java
@Retryable(
    includes = TransientGatewayException.class,   // só erros transitórios
    maxRetries = 3,
    delay = 200, multiplier = 2, jitter = 100, maxDelay = 3000)
public ChargeResult charge(ChargeRequest request, String idempotencyKey) { ... }
```

- Funciona por proxy AOP (como `@Transactional`): chamada interna na mesma classe não aplica o retry.
- Mapeie no cliente HTTP só os erros retentáveis para a exceção incluída; 4xx de negócio viram outra exceção, sem retry.
- Envie a chave de idempotência quando a operação remota cria efeito (cobrança, pedido).
- Para uso programático, `RetryTemplate` com `RetryPolicy`.

Restrinja a exceção incluída a erros transitórios; um `@Retryable` que cobre qualquer 4xx repete chamadas que nunca vão passar.

## Resilience4j

Use quando precisar de circuit breaker, bulkhead ou rate limiter, ou em versões do Spring anteriores à 7.

```yaml
resilience4j:
  circuitbreaker:
    instances:
      paymentGateway:
        slidingWindowType: COUNT_BASED
        slidingWindowSize: 50
        failureRateThreshold: 50
        slowCallDurationThreshold: 2s
        slowCallRateThreshold: 50
        waitDurationInOpenState: 30s
        permittedNumberOfCallsInHalfOpenState: 5
  retry:
    instances:
      paymentGateway:
        maxAttempts: 3                   # inclui a chamada original
        waitDuration: 200ms
        enableExponentialBackoff: true
        exponentialBackoffMultiplier: 2
        enableRandomizedWait: true       # jitter
        retryExceptions:
          - com.example.gateway.TransientGatewayException
  bulkhead:
    instances:
      paymentGateway:
        maxConcurrentCalls: 20
        maxWaitDuration: 0
```

Backoff exponencial e espera aleatória podem ser ligados juntos: com `enableExponentialBackoff` e `enableRandomizedWait` verdadeiros, a configuração usa `IntervalFunction.ofExponentialRandomBackoff` (verificado no código-fonte de `CommonRetryConfigurationProperties` em 12/12/2026). Propriedades relacionadas: `randomizedWaitFactor` (no intervalo [0, 1)) e `exponentialMaxWaitDuration` (teto do atraso). Ambas só têm efeito com `waitDuration` definido.

```yaml
resilience4j:
  retry:
    instances:
      paymentGateway:
        maxAttempts: 3
        waitDuration: 200ms
        enableExponentialBackoff: true
        exponentialBackoffMultiplier: 2
        enableRandomizedWait: true
        randomizedWaitFactor: 0.5
        exponentialMaxWaitDuration: 3s
```

Equivalente programático:

```java
RetryConfig config = RetryConfig.custom()
        .maxAttempts(3)                                   // inclui a chamada original
        .intervalFunction(IntervalFunction.ofExponentialRandomBackoff(
                Duration.ofMillis(200), 2.0, 0.5, Duration.ofSeconds(3)))
        .retryExceptions(TransientGatewayException.class)
        .build();
```

Antes de adotar: a operação é idempotente (ou leva chave de idempotência), o tempo total (tentativas × timeout + atrasos até o teto) cabe no timeout do chamador, e há orçamento de retries contra tempestade. Confirme o comportamento na versão do Resilience4j do projeto, com um teste que conte as tentativas e verifique os limites do atraso.

Ordem padrão de decoradores no Resilience4j com Spring: Retry envolve CircuitBreaker, que envolve RateLimiter, TimeLimiter e Bulkhead. Com o retry por fora, cada tentativa conta no circuito.

## Timeouts do cliente HTTP

| Cliente | Onde configurar |
| --- | --- |
| `RestClient` / `RestTemplate` | `ClientHttpRequestFactory` (por exemplo, `JdkClientHttpRequestFactory` com `connectTimeout` e `readTimeout`) |
| `WebClient` | Timeouts do `HttpClient` do Reactor Netty (`responseTimeout`, opção de conexão) |
| OpenFeign | `connectTimeout` e `readTimeout` por cliente |

## Testes

- WireMock com cenários (`inScenario`) para falhar N vezes e depois responder 200; verifique o número exato de chamadas.
- Verifique que 400 e 422 não geram retry.
- Teste o circuito: falhas até abrir, resposta rápida com o circuito aberto, half-open e fechamento.
- Não meça jitter com asserções de tempo exato; verifique limites (mínimo e máximo).

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| `@Retryable`, `@ConcurrencyLimit`, `RetryTemplate` | https://docs.spring.io/spring-framework/reference/core/resilience.html |
| Resilience4j (circuit breaker, retry, bulkhead, ordem dos aspectos) | https://resilience4j.readme.io/docs |
| Timeouts dos clientes HTTP do Spring | https://docs.spring.io/spring-framework/reference/integration/rest-clients.html |
| `Retry-After` e semântica de `429`/`503` | RFC 9110, seção 10.2.3, e RFC 6585, seção 4 |
| Fundamento de backoff com jitter, timeouts e retries em camadas | AWS Builders' Library: https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/ |
