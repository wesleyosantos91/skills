# Mapeamento entre Spring Boot, Quarkus e Jakarta EE

Use nas duas direções. Equivalência de conceito não garante equivalência de comportamento: confirme escopos, ordem de inicialização, transações e tratamento de erro com testes.

| Tema | Spring Boot | Quarkus | Jakarta EE |
| --- | --- | --- | --- |
| Injeção | `@Component`, `@Service`, `@Autowired`, construtor | CDI (ArC) com `@ApplicationScoped`, `@Inject`; injeção por construtor | CDI `@ApplicationScoped`, `@Inject` |
| Configuração | `@ConfigurationProperties`, `application.properties`/`yaml`, perfis | `@ConfigMapping` (SmallRye Config), perfis `%dev`/`%prod` | MicroProfile Config (`@ConfigProperty`) quando disponível no servidor |
| REST | Spring MVC / WebFlux (`@RestController`) | Quarkus REST (Jakarta REST: `@Path`, `@GET`) | Jakarta REST |
| Cliente HTTP | `RestClient`, `WebClient`, interfaces HTTP | REST Client (`@RegisterRestClient`) | Jakarta REST Client / MicroProfile Rest Client |
| Persistência | Spring Data JPA | Hibernate ORM com Panache, ou extensão Spring Data JPA | Jakarta Persistence |
| Transações | `@Transactional` (Spring) | `@Transactional` (Jakarta) | `@Transactional` (Jakarta) |
| Validação | Jakarta Validation | Jakarta Validation (Hibernate Validator) | Jakarta Validation |
| Segurança | Spring Security | Quarkus Security, OIDC | Jakarta Security |
| Mensageria | Spring Kafka, Spring Cloud Stream, Spring JMS | Messaging com SmallRye Reactive Messaging (Kafka, AMQP) | Jakarta Messaging |
| Agendamento | `@Scheduled` | `@Scheduled` (Quarkus Scheduler) | Jakarta Concurrency / EJB Timer |
| Observabilidade | Actuator, Micrometer, OpenTelemetry | SmallRye Health, Micrometer, OpenTelemetry | MicroProfile Health/Telemetry quando disponível |
| Testes | `@SpringBootTest`, slices, Testcontainers | `@QuarkusTest`, Dev Services, Testcontainers | Arquillian ou testes do servidor |
| Startup e nativo | AOT cache, CDS, Spring AOT, GraalVM | Processamento em build, AOT, native image | Depende do servidor |

## Camada de compatibilidade Spring no Quarkus

Extensões que aceitam um subconjunto de anotações e APIs do Spring: `spring-di`, `spring-web`, `spring-data-jpa` (e outras listadas nos guias). Use para migrar em etapas; confira nos guias o que **não** é suportado.

## Lacunas comuns

- Recursos sem equivalente direto (auto-configuração personalizada, `BeanPostProcessor`, AOP baseada em proxies do Spring, starters de terceiros).
- Diferenças de escopo e proxies entre o contêiner do Spring e o CDI.
- Reflexão e geração dinâmica em native image.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Compatibilidade Spring no Quarkus | https://quarkus.io/guides/spring-di , https://quarkus.io/guides/spring-web e https://quarkus.io/guides/spring-data-jpa |
| Guias do Quarkus | https://quarkus.io/guides/ |
| Documentação do Spring Boot | https://docs.spring.io/spring-boot/ |
| Especificações do Jakarta EE | https://jakarta.ee/specifications/ |
