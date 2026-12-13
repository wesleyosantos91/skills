# Testes em Java

Convenções comuns; confira as do projeto (build e testes existentes), que prevalecem.

## Nomes e execução

| Tipo | Sufixo padrão | Plugin Maven | Gradle |
| --- | --- | --- | --- |
| Unitário | `*Test.java` | Surefire (`test`) | `test` |
| Integração | `*IT.java` | Failsafe (`integration-test`, `verify`) | source set ou task própria (`integrationTest`) |

- Surefire inclui por padrão `**/Test*.java`, `**/*Test.java`, `**/*Tests.java` e `**/*TestCase.java`; projetos que restringem a `*Test` deixam `*Tests` sem executar. Confira o `<includes>`.
- Failsafe inclui por padrão `**/IT*.java`, `**/*IT.java` e `**/*ITCase.java`.
- Teste que não roda não é teste: depois de criar, confirme que aparece no relatório.

## JUnit (5 ou 6)

- `@DisplayName` com o cenário BDD quando ajudar a rastreabilidade.
- `@ParameterizedTest` para limites e tabelas de casos.
- AssertJ para asserções legíveis; `assertThatThrownBy` para exceções.
- Relógio injetável (`Clock`) em vez de `Instant.now()` no código de produção.

## Spring Boot

| Necessidade | Recurso |
| --- | --- |
| Camada web isolada | `@WebMvcTest` com `MockMvc` ou `MockMvcTester` (asserções AssertJ, Spring Framework 6.2+), ou `@WebFluxTest` |
| Repositório e SQL | `@DataJdbcTest` / `@DataJpaTest` com banco real via Testcontainers (desligue o banco embutido com `@AutoConfigureTestDatabase(replace = Replace.NONE)` quando não usar `@ServiceConnection`) |
| Aplicação inteira | `@SpringBootTest`, só quando o comportamento exige o contexto completo |
| Contêineres | `@Testcontainers` com `@ServiceConnection` (Spring Boot 3.1 ou superior) |
| Dublês de bean | `@MockitoBean` (o `@MockBean` foi depreciado no 3.4 e removido no Spring Boot 4) |

Spring Boot 4: cada fatia de teste vem do starter de teste da tecnologia (por exemplo, `spring-boot-starter-webmvc-test`, `spring-boot-starter-data-jpa-test`); `@SpringBootTest` não configura mais `MockMvc` sozinho (use `@AutoConfigureMockMvc`); `RestTestClient` substitui `TestRestTemplate`. Fonte: guia de migração do Spring Boot 4.0.

Contextos Spring são caros: reutilize configuração para aproveitar o cache de contexto e evite `@MockitoBean` espalhados, que criam contextos novos.

## Testcontainers

- Imagem com versão fixa igual à de produção (`postgres:<versão de produção>`, não `latest`).
- Testcontainers 2.x renomeou os artefatos com o prefixo `testcontainers-` (`org.testcontainers:testcontainers-postgresql`, `testcontainers-junit-jupiter`) e removeu o suporte a JUnit 4; confira a versão do projeto.
- Sem Docker disponível, registre os testes de integração como NOT RUN; não os troque por banco em memória silenciosamente.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| JUnit (anotações, extensões, parametrizados) | https://docs.junit.org/current/user-guide/ |
| AssertJ | https://assertj.github.io/doc/ |
| Mockito | https://javadoc.io/doc/org.mockito/mockito-core/latest/org/mockito/Mockito.html |
| Testes no Spring Boot (fatias, `@ServiceConnection`) | https://docs.spring.io/spring-boot/reference/testing/ |
| Testes no Spring Framework (`MockMvcTester`, `WebTestClient`) | https://docs.spring.io/spring-framework/reference/testing.html |
| Testcontainers para Java | https://java.testcontainers.org/ |
| Surefire e Failsafe (inclusões padrão) | https://maven.apache.org/surefire/maven-surefire-plugin/test-mojo.html e https://maven.apache.org/surefire/maven-failsafe-plugin/integration-test-mojo.html |
