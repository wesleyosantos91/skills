# Quarkus 4 com OpenAPI Generator

Configuração **compilada e executada** em 13/12/2026 com Quarkus 4.0.2, Java 25 e `openapi-generator-maven-plugin` 7.28.0: POST → 201 com `Location`, GET → 200 ou 404, corpo inválido → 400.

## Duas opções

| Opção | Estado em 13/12/2026 | Quando |
| --- | --- | --- |
| Plugin do OpenAPI Generator, gerador `jaxrs-spec`, library `quarkus` | Estável (7.28.0) | Padrão recomendado |
| Extensão Quarkiverse `quarkus-openapi-generator-server` | 3.0.0.Beta1 para Quarkus 4 (a linha 2.x atende Quarkus 3) | Só se aceitar versão Beta; reavalie quando sair a 3.0.0 final |

## pom.xml (trecho)

```xml
<properties>
  <maven.compiler.release>25</maven.compiler.release>
  <quarkus.platform.version>4.0.2</quarkus.platform.version>
  <openapi-generator.version>7.28.0</openapi-generator.version>
</properties>

<dependencies>
  <dependency><groupId>io.quarkus</groupId><artifactId>quarkus-rest-jackson</artifactId></dependency>
  <dependency><groupId>io.quarkus</groupId><artifactId>quarkus-hibernate-validator</artifactId></dependency>
</dependencies>

<plugin>
  <groupId>org.openapitools</groupId>
  <artifactId>openapi-generator-maven-plugin</artifactId>
  <version>${openapi-generator.version}</version>
  <executions>
    <execution>
      <goals><goal>generate</goal></goals>
      <configuration>
        <inputSpec>${project.basedir}/src/main/openapi/pessoas.yaml</inputSpec>
        <generatorName>jaxrs-spec</generatorName>
        <library>quarkus</library>
        <apiPackage>com.example.pessoas.api</apiPackage>
        <modelPackage>com.example.pessoas.api.model</modelPackage>
        <generateApiTests>false</generateApiTests>
        <generateModelTests>false</generateModelTests>
        <generateApiDocumentation>false</generateApiDocumentation>
        <generateModelDocumentation>false</generateModelDocumentation>
        <generateSupportingFiles>false</generateSupportingFiles>
        <configOptions>
          <interfaceOnly>true</interfaceOnly>
          <useJakartaEe>true</useJakartaEe>
          <useTags>true</useTags>
          <useBeanValidation>true</useBeanValidation>
          <returnResponse>true</returnResponse>
          <useSwaggerAnnotations>false</useSwaggerAnnotations>
          <openApiNullable>false</openApiNullable>
          <generatePom>false</generatePom>
          <sourceFolder>src/main/java</sourceFolder>
        </configOptions>
      </configuration>
    </execution>
  </executions>
</plugin>
```

## Opções que importam (gerador `jaxrs-spec`, 7.28.0)

| Opção | Valor | Por quê |
| --- | --- | --- |
| `library` | `quarkus` | Templates para Quarkus |
| `interfaceOnly` | `true` | Só interfaces Jakarta REST (`@Path`, `@GET`) e modelos |
| `useJakartaEe` | `true` | Padrão é `false` (`javax`): obrigatório no Quarkus 3+ |
| `returnResponse` | `true` | Métodos retornam `Response`: controle de status e `Location` |
| `useSwaggerAnnotations` | `false` | Padrão é `true` e exige a biblioteca Swagger; desnecessário |
| `useMicroProfileOpenAPIAnnotations` | opcional | Anotações MicroProfile OpenAPI (só com library `quarkus`) |
| `useMutiny` / `supportAsync` | opcional | `Uni` ou `CompletionStage` para endpoints assíncronos |
| `generatePom` | `false` | Padrão `true` gera `pom.xml` próprio |
| `sourceFolder` | `src/main/java` | Padrão `src/gen/java` |

## Implementação

```java
@ApplicationScoped
public class PessoasResource implements PessoasApi {

    private final PessoaService service;

    PessoasResource(PessoaService service) { this.service = service; }

    @Override
    public Response criarPessoa(PessoaRequest request) {
        var pessoa = service.criar(request.getNome(), request.getEmail());
        return Response.created(URI.create("/pessoas/" + pessoa.getId())).entity(pessoa).build();
    }

    @Override
    public Response buscarPessoa(UUID id) {
        return service.buscar(id).map(p -> Response.ok(p).build())
                .orElse(Response.status(Response.Status.NOT_FOUND).build());
    }
}
```

Declare o escopo CDI explicitamente. No teste de 13/12/2026, sem anotação de escopo o recurso não manteve estado entre requisições (nova instância por requisição).

## Erros como Problem Details

Por padrão, a violação de validação respondeu `400` com `application/json`, não `application/problem+json`. Se o contrato declara Problem Details, implemente `@ServerExceptionMapper` (ou `ExceptionMapper`) para `ConstraintViolationException` e exceções de negócio, produzindo `application/problem+json` com `type`, `title`, `status` e `detail`.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Opções do gerador `jaxrs-spec` | https://openapi-generator.tech/docs/generators/jaxrs-spec/ |
| Quarkus REST (recursos, mapeadores de exceção) | https://quarkus.io/guides/rest |
| Validação | https://quarkus.io/guides/validation/ |
| Publicar o contrato e Swagger UI | https://quarkus.io/guides/openapi-swaggerui |
| Extensão Quarkiverse | https://docs.quarkiverse.io/quarkus-openapi-generator/dev/index.html |
