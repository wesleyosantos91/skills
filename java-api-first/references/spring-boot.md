# Spring Boot 4 com OpenAPI Generator

Configuração **compilada e executada** em 13/12/2026 com Spring Boot 4.2.0, Java 25 e `openapi-generator-maven-plugin` 7.28.0 (versões mais recentes no Maven Central nessa data): POST → 201 com `Location`, GET → 200 ou 404, corpo inválido → 400 `application/problem+json`.

## pom.xml

```xml
<parent>
  <groupId>org.springframework.boot</groupId>
  <artifactId>spring-boot-starter-parent</artifactId>
  <version>4.2.0</version>
  <relativePath/>
</parent>

<properties>
  <java.version>25</java.version>
  <openapi-generator.version>7.28.0</openapi-generator.version>
</properties>

<dependencies>
  <dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-webmvc</artifactId>
  </dependency>
  <dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-validation</artifactId>
  </dependency>
</dependencies>

<build>
  <plugins>
    <plugin>
      <groupId>org.openapitools</groupId>
      <artifactId>openapi-generator-maven-plugin</artifactId>
      <version>${openapi-generator.version}</version>
      <executions>
        <execution>
          <goals><goal>generate</goal></goals>
          <configuration>
            <inputSpec>${project.basedir}/src/main/resources/openapi/pessoas.yaml</inputSpec>
            <generatorName>spring</generatorName>
            <apiPackage>com.example.pessoas.api</apiPackage>
            <modelPackage>com.example.pessoas.api.model</modelPackage>
            <generateApiTests>false</generateApiTests>
            <generateModelTests>false</generateModelTests>
            <generateApiDocumentation>false</generateApiDocumentation>
            <generateModelDocumentation>false</generateModelDocumentation>
            <generateSupportingFiles>false</generateSupportingFiles>
            <configOptions>
              <interfaceOnly>true</interfaceOnly>
              <useSpringBoot4>true</useSpringBoot4>
              <useJackson3>true</useJackson3>
              <useTags>true</useTags>
              <skipDefaultInterface>true</skipDefaultInterface>
              <useBeanValidation>true</useBeanValidation>
              <openApiNullable>false</openApiNullable>
              <documentationProvider>none</documentationProvider>
              <annotationLibrary>none</annotationLibrary>
            </configOptions>
          </configuration>
        </execution>
      </executions>
    </plugin>
  </plugins>
</build>
```

## Opções que importam (gerador `spring`, 7.28.0)

| Opção | Valor | Por quê |
| --- | --- | --- |
| `interfaceOnly` | `true` | Gera só interfaces e modelos; o controller é seu |
| `useSpringBoot4` | `true` | Código e dependências para Boot 4 (ativa `useJakartaEe`) |
| `useJackson3` | `true` | Jackson 3, o preferido pelo Boot 4; só permitido com `useSpringBoot4` |
| `useTags` | `true` | Uma interface por tag (`PessoasApi`), não por primeiro segmento do path |
| `skipDefaultInterface` | `true` | Sem implementação `default` que responde 501: esquecer um método vira erro de compilação |
| `useBeanValidation` | `true` | `@Valid`, `@NotNull`, `@Size`, `@Email` a partir do schema |
| `openApiNullable` | `false` | Evita `jackson-databind-nullable` (`JsonNullable`); ligue só se precisar distinguir ausente de `null` em PATCH |
| `documentationProvider` / `annotationLibrary` | `none` | Sem anotações Swagger no código gerado; para publicar o contrato, use `source` ou springdoc |
| `useResponseEntity` | `true` (padrão) | Controle de status e cabeçalhos (`Location`) |
| `reactive` | `false` (padrão) | `true` gera `Mono`/`Flux` para WebFlux |
| `delegatePattern` | `false` (padrão) | Alternativa a `interfaceOnly` com controller gerado e delegate |

## Implementação

```java
@RestController
class PessoasController implements PessoasApi {

    private final PessoaService service;

    PessoasController(PessoaService service) { this.service = service; }

    @Override
    public ResponseEntity<PessoaResponse> criarPessoa(PessoaRequest request) {
        var pessoa = service.criar(request.getNome(), request.getEmail());
        return ResponseEntity.created(URI.create("/pessoas/" + pessoa.getId())).body(pessoa);
    }

    @Override
    public ResponseEntity<PessoaResponse> buscarPessoa(UUID id) {
        return service.buscar(id).map(ResponseEntity::ok).orElse(ResponseEntity.notFound().build());
    }
}
```

Aviso conhecido: o código gerado (7.28.0) usa `org.springframework.lang.Nullable`, depreciada no Spring Framework 7; o build compila com aviso de depreciação. Não edite o código gerado: aceite o aviso ou exclua o diretório gerado do `-Werror`.

As anotações de mapeamento (`@RequestMapping`, `@PathVariable`, `@RequestBody`, `@Valid`) estão na interface gerada; não as repita.

## Problem Details

`spring.mvc.problemdetails.enabled=true` faz erros do Spring MVC (inclusive validação) saírem como `application/problem+json` (RFC 9457). Erros de negócio: `ErrorResponseException` ou `@ExceptionHandler` em `@RestControllerAdvice` retornando `ProblemDetail`.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Opções do gerador `spring` | https://openapi-generator.tech/docs/generators/spring/ |
| Plugin Maven (todas as opções) | https://github.com/OpenAPITools/openapi-generator/tree/master/modules/openapi-generator-maven-plugin |
| Respostas de erro no Spring MVC | https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-ann-rest-exceptions.html |
| Propriedades do Spring Boot | https://docs.spring.io/spring-boot/appendix/application-properties/index.html |
| Publicar documentação a partir do código | https://springdoc.org/ |
