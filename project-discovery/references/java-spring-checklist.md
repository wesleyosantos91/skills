# Checklist Java/Spring

| Item | Onde olhar |
| --- | --- |
| Versão do Java | `maven.compiler.release` / `java.version` no `pom.xml`; `toolchain` no Gradle; `.java-version`, `.sdkmanrc` |
| Versão do Spring Boot | `parent` do `pom.xml` ou BOM importado; plugin `org.springframework.boot` no Gradle |
| Versões efetivas | `./mvnw help:effective-pom` ou `./gradlew dependencies` (podem usar rede; peça autorização em ambiente restrito) |
| Módulos | `<modules>` no `pom.xml`; `settings.gradle(.kts)` |
| Ponto de entrada | Classe com `@SpringBootApplication` |
| Organização | Árvore de `src/main/java`: por feature, por camada técnica (`controller/`, `service/`, `repository/`) ou híbrida |
| Persistência | Starters: `data-jpa`, `jdbc`, `data-jdbc`, `r2dbc`, `data-mongodb`; MyBatis, jOOQ |
| Migrações | `flyway-core` (`db/migration`), `liquibase-core` (`db/changelog`); no Spring Boot 4, a auto-configuração exige o starter (`spring-boot-starter-flyway`, `spring-boot-starter-liquibase`) |
| Mensageria | `spring-kafka`, `spring-boot-starter-amqp`, Spring Cloud AWS (SQS), Avro / Schema Registry |
| Clientes HTTP | `RestClient`, `WebClient`, OpenFeign, clientes gerados de OpenAPI |
| Contratos | `@RestController`, springdoc-openapi, `openapi-generator` no build |
| Configuração | `application*.yml` / `.properties`, `@ConfigurationProperties`, perfis |
| Testes | Surefire e Failsafe (includes), JUnit (5 ou 6), Testcontainers (1.x ou 2.x), ArchUnit, Spring Cloud Contract |
| Qualidade | Spotless, Checkstyle, JaCoCo, PIT |
| Observabilidade | Actuator, Micrometer, OpenTelemetry (agente ou starter) |
| Runtime | Virtual Threads (`spring.threads.virtual.enabled`), GraalVM native, AOT / CDS no Dockerfile |
| Sinais de Spring Boot 4 (confirme pela versão do parent) | Starters `spring-boot-starter-webmvc` e `*-test` por tecnologia; Jackson 3 com group `tools.jackson` (exceto `jackson-annotations`, que continua em `com.fasterxml.jackson.core`); `@MockitoBean` no lugar de `@MockBean` |

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| POM efetivo e herança | https://maven.apache.org/plugins/maven-help-plugin/effective-pom-mojo.html |
| Árvore de dependências | https://maven.apache.org/plugins/maven-dependency-plugin/tree-mojo.html e `gradle dependencies` (https://docs.gradle.org/current/userguide/viewing_debugging_dependencies.html) |
| Propriedades e auto-configuração do Spring Boot | https://docs.spring.io/spring-boot/reference/ |
