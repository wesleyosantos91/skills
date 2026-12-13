---
name: java-api-first
description: >-
  Exclusiva para projetos Java (Spring Boot 4 e Quarkus 4). Implementa APIs no
  fluxo API-first: o contrato OpenAPI é a fonte da verdade e o OpenAPI Generator
  gera no build as interfaces e os modelos (POJOs) que o código implementa, sem
  editar código gerado. Cobre configuração Maven e Gradle, opções do gerador,
  validação, Problem Details, lint e detecção de quebra de contrato no CI. Use
  ao criar ou migrar API Java contract-first ou configurar geração de código a
  partir de OpenAPI. Não use para API code-first nem para clientes em outra
  linguagem.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Java API First

## Objetivo

Manter contrato e implementação sempre iguais: o arquivo OpenAPI versionado gera, a cada build, as interfaces e os modelos Java; o código de aplicação só implementa as interfaces, e qualquer divergência quebra a compilação ou o CI.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Contrato OpenAPI (arquivo e versão da especificação) | Crie o contrato antes do código; sem contrato aprovado, não gere implementação |
| Framework e versão (Spring Boot 4.x ou Quarkus 4.x), JDK, Maven ou Gradle | Leia o build |
| Pacotes de destino para API e modelos | Derive do pacote base do projeto |
| Projeto legado com swagger-codegen ou OpenAPI Generator antigo | Trate como migração (`references/contract-workflow.md`) |

## Fluxo de execução

1. **Contrato:** arquivo em `src/main/resources/openapi/` (Spring) ou `src/main/openapi/` (Quarkus), com `operationId` em toda operação, `tags` para agrupar interfaces, schemas em `components` e erros como `application/problem+json`.
2. **Lint do contrato** antes de gerar (Spectral ou equivalente do projeto).
3. **Gerador no build:** OpenAPI Generator com `interfaceOnly=true`, saída em `target/generated-sources` (ou `build/generated`), nunca versionada (`references/spring-boot.md`, `references/quarkus.md`).
4. **Implementação:** uma classe por interface gerada (`implements XApi`), anotada como bean do framework; o mapeamento entre modelos gerados e domínio fica fora das classes geradas.
5. **Erros:** respostas de erro no formato declarado no contrato (Problem Details, RFC 9457).
6. **Testes:** teste de API que exercita status, cabeçalhos e corpo de cada operação, mais validação de entrada inválida.
7. **CI:** compara o contrato com a versão publicada e falha em mudança incompatível sem nova versão.

## Regras de decisão

- O contrato manda: mudar comportamento exige mudar o contrato primeiro, revisado e versionado.
- Nunca edite código gerado; personalize por opções do gerador, `typeMappings`/`importMappings` ou templates próprios versionados.
- Fixe a versão do OpenAPI Generator no build; atualizá-la é mudança revisada (o código gerado muda).
- Use OpenAPI 3.0.x para máxima compatibilidade; 3.1 tem suporte declarado como beta no OpenAPI Generator: valide o código gerado.
- Modelos gerados são DTOs da borda HTTP; não os use como entidades de persistência.
- Extensão Quarkiverse do gerador para servidor no Quarkus 4: só em versão Beta na data desta Skill; use o plugin do OpenAPI Generator até haver versão estável.

## Restrições

- Não altere contrato aprovado sem autorização.
- Não versione código gerado nem desligue validação gerada para "fazer passar".
- Não copie código de exemplo de terceiros sem verificar a licença.

## Contrato de saída

Contrato válido e com lint aprovado, configuração do gerador no build com versão fixa, classes de implementação, tratamento de erro conforme o contrato, testes por operação e verificação de quebra de contrato no CI. Registre versões de framework e gerador usadas.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/spring-boot.md` | Projeto Spring Boot 4: plugin, opções do gerador `spring`, implementação, Problem Details |
| `references/quarkus.md` | Projeto Quarkus 4: gerador `jaxrs-spec` com library `quarkus`, implementação, escopo, erros |
| `references/contract-workflow.md` | Layout do contrato, lint, Gradle, quebra de contrato, personalização, migração do swagger-codegen |
