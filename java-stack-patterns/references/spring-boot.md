# Spring Boot

Documentação oficial: https://docs.spring.io/spring-boot/ e https://docs.spring.io/spring-framework/reference/

## Configuração tipada e validada

```java
@Validated
@ConfigurationProperties(prefix = "app.payment")
public record PaymentProperties(
        @NotNull URI apiUrl,
        @NotNull Duration timeout,
        @Min(0) @Max(5) int maxRetries) {}
```

Registre com `@ConfigurationPropertiesScan` ou `@EnableConfigurationProperties`. Falta de propriedade obrigatória falha na inicialização, não em produção.

## Injeção e beans

- Injeção por construtor (com um único construtor, sem anotação).
- `@ConditionalOnProperty` e `@Profile` para variar beans por ambiente; evite `@Profile("!test")` para esconder integração em teste (prefira configurar o teste).

## Transações

- `@Transactional` no serviço, no método que define a unidade de trabalho; leitura com `readOnly = true`.
- Funciona por proxy: chamada interna na mesma classe não abre transação.
- Nunca chame serviço remoto dentro da transação; publique eventos por Outbox ou `@TransactionalEventListener(phase = AFTER_COMMIT)`.
- `spring.jpa.open-in-view=false` para não carregar dados preguiçosos na camada web.

## Segurança (resource server JWT)

```java
@Bean
SecurityFilterChain api(HttpSecurity http) throws Exception {
    return http
            .csrf(csrf -> csrf.disable())                  // API stateless com token no header
            .sessionManagement(s -> s.sessionCreationPolicy(SessionCreationPolicy.STATELESS))
            .authorizeHttpRequests(auth -> auth
                    .requestMatchers("/actuator/health/**").permitAll()
                    .requestMatchers("/api/v1/admin/**").hasRole("ADMIN")
                    .anyRequest().authenticated())
            .oauth2ResourceServer(oauth2 -> oauth2.jwt(Customizer.withDefaults()))
            .build();
}
```

Desabilitar CSRF só vale para API sem cookies de sessão. Autorização por recurso (o pedido pertence ao usuário?) fica no serviço ou em `@PreAuthorize` com expressão sobre o recurso.

## Mensageria

- Kafka: `@KafkaListener` com `DefaultErrorHandler`, DLT e ACK depois do commit do efeito.
- SQS: Spring Cloud AWS `@SqsListener`, com DLQ configurada na fila.
- Consumidor idempotente: registre o ID do evento na mesma transação do efeito.

## Agendamento

```java
@Scheduled(fixedDelayString = "${app.cleanup.interval:PT1H}")
@SchedulerLock(name = "cleanupExpiredOrders", lockAtMostFor = "PT10M", lockAtLeastFor = "PT1M")
public void cleanupExpiredOrders() { ... }
```

Com várias réplicas, use lock distribuído (ShedLock) ou o agendador da plataforma; sem lock, o job roda em todas.

## Cache

`@Cacheable` com chave explícita e TTL configurado no provedor (Caffeine, Redis); `@CacheEvict` na escrita. Cache sem TTL nem invalidação vira fonte de dados divergente.

## Execução assíncrona

O Spring Boot configura um `ThreadPoolTaskExecutor` (ou Virtual Threads com `spring.threads.virtual.enabled=true`); dimensione fila e tamanho (`spring.task.execution.pool.*`) ou declare executores nomeados por finalidade.

## Observabilidade

Actuator com health de liveness e readiness separados (grupos de probes ativos por padrão no Spring Boot 4; no 3.x, `management.endpoint.health.probes.enabled=true` fora do Kubernetes), Micrometer para métricas e tracing via Micrometer Tracing ou agente OpenTelemetry.

## Testes

`@WebMvcTest`, `@DataJdbcTest` / `@DataJpaTest` com Testcontainers e `@ServiceConnection`, `@SpringBootTest` só quando necessário; reutilize configuração para aproveitar o cache de contexto. Dublês com `@MockitoBean` (o `@MockBean` foi removido no Spring Boot 4).

## Spring Boot 4

Auto-configuração modular: tecnologias como Flyway exigem o starter próprio (`spring-boot-starter-flyway`), e os testes usam starters `-test` por tecnologia. Jackson 3 substitui o Jackson 2. Confira o guia de migração (https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide) e os prazos de suporte de cada linha em https://spring.io/projects/spring-boot#support.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Referência e propriedades | https://docs.spring.io/spring-boot/reference/ e https://docs.spring.io/spring-boot/appendix/application-properties/ |
| Guia de migração do 4.0 | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide |
| Spring Security | https://docs.spring.io/spring-security/reference/ |
