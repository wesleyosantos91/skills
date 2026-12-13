# REST com Java/Spring

Documentação oficial: Spring MVC (https://docs.spring.io/spring-framework/reference/web/webmvc.html), tratamento de erros com `ProblemDetail` (https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-ann-rest-exceptions.html).

## Estrutura

- Controllers por recurso e versão; DTOs de request e response como `record`.
- Bean Validation (`@Valid`, `@NotBlank`, `@Size`) na borda; regra de negócio no domínio.
- `@RestControllerAdvice` central que traduz exceções em `ProblemDetail`; ative `spring.mvc.problemdetails.enabled=true` para os erros do próprio framework.

```java
@ExceptionHandler(DuplicateCodeException.class)
ResponseEntity<ProblemDetail> duplicate(DuplicateCodeException ex) {
    var pd = ProblemDetail.forStatusAndDetail(HttpStatus.CONFLICT, ex.getMessage());
    pd.setType(URI.create("https://api.example.com/problems/duplicate-code"));
    pd.setTitle("Código já cadastrado");
    pd.setProperty("code", "DUPLICATE_CODE");
    return ResponseEntity.status(HttpStatus.CONFLICT).body(pd);
}
```

## Armadilhas conhecidas

- **Spring Boot 4 usa Jackson 3** (pacotes `tools.jackson.*`, padrões diferentes em algumas features): confira a configuração herdada do Jackson 2 no guia de migração do Boot.

- **Coerção de tipos do Jackson:** por padrão, `"123"` vira número e `123` vira `String`. `MapperFeature.ALLOW_COERCION_OF_SCALARS` continua existindo no Jackson 3 (padrão `true`), mas a configuração granular de coerção é a forma mais precisa. Teste o tipo errado de cada campo.
- **Campos desconhecidos:** decida se rejeita (`FAIL_ON_UNKNOWN_PROPERTIES`) e aplique de forma consistente. No Jackson 3 o padrão dessa feature é `false`; para rejeitar, ligue explicitamente.

Jackson 3 (Spring Boot 4) — o `JsonMapper` é imutável e configurado pelo builder:

```java
import tools.jackson.databind.DeserializationFeature;
import tools.jackson.databind.cfg.CoercionAction;
import tools.jackson.databind.cfg.CoercionInputShape;
import tools.jackson.databind.json.JsonMapper;
import tools.jackson.databind.type.LogicalType;

JsonMapper mapper = JsonMapper.builder()
        .enable(DeserializationFeature.FAIL_ON_UNKNOWN_PROPERTIES)          // se o contrato rejeita campos extras
        .withCoercionConfig(LogicalType.Integer, c -> c.setCoercion(CoercionInputShape.String, CoercionAction.Fail))
        .withCoercionConfig(LogicalType.Float, c -> c.setCoercion(CoercionInputShape.String, CoercionAction.Fail))
        .withCoercionConfig(LogicalType.Boolean, c -> c.setCoercion(CoercionInputShape.String, CoercionAction.Fail))
        .withCoercionConfig(LogicalType.Textual, c -> c.setCoercion(CoercionInputShape.Integer, CoercionAction.Fail))
        .build();
```

No Spring Boot 4, aplique essas opções pelo mecanismo de customização do builder do Jackson que o Boot oferece, em vez de criar um mapper paralelo, para não perder a configuração automática. No Jackson 2 (Spring Boot 3), o equivalente é `coercionConfigFor(...)` no `ObjectMapper` (pacotes `com.fasterxml.jackson.*`), que é mutável. Fontes, verificadas em 12/12/2026 no código-fonte: `MapperFeature.java` e `cfg/MapperBuilder.java` no branch 3.x de https://github.com/FasterXML/jackson-databind.
- **`produces` em operações com efeito:** sem `produces`, um `POST` com `Accept` incompatível pode executar e gravar antes de o framework responder `406`. Declare `produces` em `POST`, `PUT` e `DELETE` e teste que nada é persistido.
- **`Location`:** use `ServletUriComponentsBuilder.fromCurrentRequest().path("/{id}")` para montar o cabeçalho.

## Testes

- `@WebMvcTest` com `MockMvc` (ou `WebTestClient`) para status, corpo, cabeçalhos e erros.
- Asserções sobre o JSON de erro completo (`type`, `status`, `code`).
- Para OpenAPI gerado (springdoc), teste que o documento é gerado e compare com o contrato versionado quando o projeto for API-first.
