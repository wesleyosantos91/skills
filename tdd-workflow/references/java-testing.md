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
| Camada web isolada | `@WebMvcTest` com `MockMvc` (ou `@WebFluxTest`) |
| Repositório e SQL | `@DataJdbcTest` / `@DataJpaTest` com banco real via Testcontainers (desligue o banco embutido) |
| Aplicação inteira | `@SpringBootTest`, só quando o comportamento exige o contexto completo |
| Contêineres | `@Testcontainers` com `@ServiceConnection` (Spring Boot 3.1 ou superior) |
| Dublês de bean | `@MockitoBean` (o `@MockBean` foi depreciado no 3.4 e removido no Spring Boot 4) |

Contextos Spring são caros: reutilize configuração para aproveitar o cache de contexto e evite `@MockitoBean` espalhados, que criam contextos novos.

## Testcontainers

- Imagem com versão fixa igual à de produção (`postgres:<versão de produção>`, não `latest`).
- Testcontainers 2.x renomeou os artefatos com o prefixo `testcontainers-` (`org.testcontainers:testcontainers-postgresql`, `testcontainers-junit-jupiter`) e removeu o suporte a JUnit 4; confira a versão do projeto.
- Sem Docker disponível, registre os testes de integração como NOT RUN; não os troque por banco em memória silenciosamente.
