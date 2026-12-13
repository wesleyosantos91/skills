# Contratos em Java/Spring

Documentação oficial: Spring Cloud Contract (https://docs.spring.io/spring-cloud-contract/reference/), WireMock (https://wiremock.org/docs/), Pact (https://docs.pact.io/). Confirme versões e opções na documentação da versão em uso.

## Spring Cloud Contract (provider)

```xml
<plugin>
  <groupId>org.springframework.cloud</groupId>
  <artifactId>spring-cloud-contract-maven-plugin</artifactId>
  <version>${spring-cloud-contract.version}</version>
  <extensions>true</extensions>
  <configuration>
    <testFramework>JUNIT5</testFramework>
    <testMode>WEBTESTCLIENT</testMode>
    <baseClassForTests>com.example.contract.ContractBase</baseClassForTests>
    <contractsDirectory>${project.basedir}/src/test/resources/contracts</contractsDirectory>
  </configuration>
</plugin>
```

Contrato em YAML, um arquivo por interação (`create_person_201.yml`, `create_person_400_validation.yml`, `get_person_404.yml`):

```yaml
description: "POST /api/persons cria pessoa e retorna 201 com Location"
request:
  method: POST
  url: /api/persons
  headers: { Content-Type: application/json }
  body: { name: "Pessoa Teste", email: "contrato@example.com", birthDate: "1991-01-15" }
response:
  status: 201
  headers: { Content-Type: application/json }
  body: { id: "00000000-0000-0000-0000-000000000001", name: "Pessoa Teste" }
  matchers:
    headers:
      - key: Location
        regex: "http://.*/api/persons/[0-9a-f-]{36}"
    body:
      - path: $.id
        type: by_regex
        value: "[0-9a-f-]{36}"
```

`ContractBase`: sobe o contexto web (ou `WebTestClient` ligado ao controller) com o serviço de domínio simulado de forma determinística. A camada HTTP (serialização, validação, `ProblemDetail`) é real.

O plugin gera o jar de stubs (`-stubs.jar`); consumidores usam `@AutoConfigureStubRunner` com as coordenadas do artefato.

## WireMock no consumidor

Sem Spring Cloud Contract, use WireMock com os mapeamentos versionados junto do contrato e, preferencialmente, gerados a partir dele. Mocks escritos à mão no consumidor divergem do provider com o tempo.

## Approval testing de JSON

- Arquivos `*.approved.json` versionados; o teste gera `*.received.json` e compara.
- Normalize campos voláteis (IDs, timestamps) antes de comparar.
- O diff do arquivo aprovado é revisado no PR como mudança de contrato.

## Validação por schema

- JSON Schema da resposta (`src/test/resources/schemas/*.json`) validado nos testes do provider (por exemplo, com `networknt/json-schema-validator`).
- API-first: valide requisições e respostas contra o OpenAPI com um validador de OpenAPI nos testes (por exemplo, `swagger-request-validator`), em vez de manter schema paralelo.

## Pact (consumer-driven)

Consumidor gera o pact em teste; o provider verifica com `@Provider` e `@PactBroker`; a CI consulta `can-i-deploy` antes de cada deploy. Use quando os consumidores evoluem em ritmos diferentes e o provider precisa saber quem usa o quê.

Pontos que decidem se o Pact protege de verdade:

| Prática | Por quê |
| --- | --- |
| **Provider states** (`given("pessoa 1 existe")`) com setup determinístico no provider (`@State`) | Sem estado preparado, a verificação passa ou falha por acaso |
| **Consumer version selectors** no provider: `mainBranch`, `deployedOrReleased` (e a branch correspondente, se houver) | Verifica o que está em produção e o que vai para produção, não um pact antigo qualquer |
| **Pending pacts** e **WIP pacts** habilitados | Contrato novo do consumidor não quebra o build do provider até ser verificado uma vez |
| `can-i-deploy --pacticipant <app> --version <sha> --to-environment <env>` antes do deploy, e `record-deployment` depois | Sem registrar o deploy, o broker não sabe o que está em cada ambiente |
| Versão do pacticipant = SHA do commit; branch publicada junto | Rastreabilidade entre contrato e código |
| Matchers por tipo e formato (`like`, `eachLike`, regex), nunca valores literais de dados voláteis | Contrato estável e significativo |

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| DSL de contrato (YAML, Groovy), matchers, modos de teste, mensageria | https://docs.spring.io/spring-cloud-contract/reference/ |
| Compatibilidade Spring Cloud × Spring Boot | https://spring.io/projects/spring-cloud (seção de releases e compatibilidade) |
| Provider states, selectors, pending e WIP pacts, `can-i-deploy` | https://docs.pact.io/ (seções "Provider", "Pact Broker" e "can-i-deploy") |
| Pact JVM (JUnit 5/6, anotações) | https://docs.pact.io/implementation_guides/jvm |
| WireMock (stubs, cenários, templates) | https://wiremock.org/docs/ |
| Validação contra OpenAPI | Especificação: https://spec.openapis.org/oas/ ; validador citado: https://bitbucket.org/atlassian/swagger-request-validator |
| JSON Schema | https://json-schema.org/specification |
