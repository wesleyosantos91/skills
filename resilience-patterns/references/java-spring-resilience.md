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

Exemplo de laboratório: `wos-lab-retry-exponential-backoff-jitter` (`PaymentGatewayClient`). Na adaptação, não retente 4xx genéricos como o laboratório faz: restrinja a erros transitórios.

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
