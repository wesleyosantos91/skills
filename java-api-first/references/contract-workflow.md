# Fluxo do contrato

## Estrutura do contrato

| Elemento | Regra |
| --- | --- |
| Versão da especificação | 3.0.x para máxima compatibilidade do gerador; 3.1 com suporte beta (testado com sucesso em 7.28.0 neste fluxo, inclusive `type: [string, 'null']`) |
| `operationId` | Em toda operação; vira nome do método |
| `tags` | Agrupa operações em interfaces (com `useTags=true`) |
| `components/schemas` | Todo corpo por `$ref`; evite schemas inline anônimos (geram nomes ruins) |
| `required`, `minLength`, `maxLength`, `pattern`, `format` | Viram anotações de Bean Validation |
| Erros | `application/problem+json` com schema de Problem Details (RFC 9457) |
| Arquivos grandes | Divida por `$ref` externos; o gerador resolve referências relativas |

## Gradle (Kotlin DSL)

Plugin `org.openapi.generator` 7.28.0 (Gradle Plugin Portal; o artefato no Maven Central está desatualizado). Configuração abaixo compilada em 13/12/2026 com Gradle 9.9.4, Spring Boot 4.2.0 (`org.springframework.boot` + `io.spring.dependency-management` 1.1.7) e Java 25.

```kotlin
plugins {
    id("org.openapi.generator") version "7.28.0"
}

openApiGenerate {
    generatorName.set("spring")               // ou "jaxrs-spec" + library.set("quarkus")
    inputSpec.set("$projectDir/src/main/resources/openapi/pessoas.yaml")
    outputDir.set(layout.buildDirectory.dir("generated/openapi").get().asFile.path)
    apiPackage.set("com.example.pessoas.api")
    modelPackage.set("com.example.pessoas.api.model")
    configOptions.set(mapOf(
        "interfaceOnly" to "true",
        "useSpringBoot4" to "true",
        "useJackson3" to "true",
        "useTags" to "true",
        "skipDefaultInterface" to "true",
        "openApiNullable" to "false",
        "documentationProvider" to "none",
        "annotationLibrary" to "none",
    ))
}

sourceSets["main"].java.srcDir(layout.buildDirectory.dir("generated/openapi/src/main/java"))
tasks.compileJava { dependsOn(tasks.openApiGenerate) }
```

## Qualidade e CI

| Verificação | Ferramenta | Falha quando |
| --- | --- | --- |
| Lint do contrato | Spectral (regras do time) | Operação sem `operationId`, erro sem Problem Details, nomes fora do padrão |
| Contrato × código | Compilação (`interfaceOnly` + `skipDefaultInterface`) | Operação nova sem implementação |
| Comportamento | Teste de API por operação | Status, cabeçalho ou corpo diferente do contrato |
| Quebra de contrato | openapi-diff (versão publicada × atual) | Campo removido, tipo alterado, novo campo obrigatório na requisição, sem nova versão |

## Personalização sem editar código gerado

- `typeMappings` / `importMappings` / `schemaMappings`: trocar um tipo do schema por uma classe existente.
- `additionalModelTypeAnnotations`: anotação extra em todos os modelos.
- Templates Mustache próprios (`templateDirectory`), versionados no projeto, revisados a cada atualização do gerador.

## Migração do swagger-codegen

| Antes | Depois |
| --- | --- |
| `io.swagger.codegen.v3:swagger-codegen-maven-plugin` + `swagger-codegen-generators` | `org.openapitools:openapi-generator-maven-plugin` 7.28.0 |
| `language`/`lang` | `generatorName` (`spring` ou `jaxrs-spec`) |
| `javax.*` no código gerado | `useSpringBoot4` (Spring) ou `useJakartaEe` (Quarkus) |
| Anotações Swagger no modelo | `annotationLibrary=none` / `useSwaggerAnnotations=false` |

Passos: trocar o plugin, gerar, ajustar as classes de implementação às novas assinaturas (nomes de métodos, tipos de retorno), rodar os testes de API e comparar o contrato publicado.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Especificação OpenAPI | https://spec.openapis.org/oas/v3.1.1.html |
| Plugins Maven e Gradle | https://openapi-generator.tech/docs/plugins/ |
| Personalização e templates | https://github.com/OpenAPITools/openapi-generator/blob/master/docs/customization.md |
| Problem Details | https://www.rfc-editor.org/rfc/rfc9457 |
| Lint | https://stoplight.io/open-source/spectral |
| Quebra de contrato | https://github.com/OpenAPITools/openapi-diff |
