---
name: java-stack-patterns
description: >-
  Exclusiva para projetos Java. Aplica e revisa padrões idiomáticos de Java
  moderno (records, sealed, pattern matching, Virtual Threads, structured
  concurrency) e dos frameworks Spring Boot, Quarkus, Micronaut e Jakarta EE /
  MicroProfile: injeção, configuração tipada, REST, persistência, mensageria,
  agendamento, cache, segurança e testes, com antipadrões a evitar. Use ao
  escrever ou revisar código Java nesses frameworks ou iniciar um projeto Java.
  Não use em projetos de outras linguagens, para tuning da JVM nem para migração
  de versão ou de framework.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Java Stack Patterns

## Objetivo

Escrever código Java idiomático para o framework **que o projeto já usa**, na versão efetiva do build, evitando padrões ultrapassados e armadilhas conhecidas.

## Escopo

- **Aplica-se a:** Java 17 ou superior com Spring Boot, Quarkus, Micronaut ou Jakarta EE / MicroProfile.
- **Não se aplica a:** outras linguagens da JVM (Kotlin, Scala) sem adaptação explícita, nem a outras stacks.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Versão do Java e do framework (efetivas no build) | Leia `pom.xml` / `build.gradle`; recurso de versão superior à do projeto não é usado |
| Framework do projeto | Descubra pelas dependências; nunca misture idiomas de frameworks diferentes |
| Convenções existentes (organização, estilo, testes) | Siga o padrão dominante no código |

## Fluxo de execução

1. Identifique Java e framework efetivos; carregue só a referência do framework.
2. Confira se o recurso de linguagem está disponível (final ou preview) na versão do projeto; recurso em preview só com `--enable-preview` já adotado pelo projeto.
3. Aplique o padrão da referência ao caso, adaptando nomes e pacotes ao projeto.
4. Revise contra os antipadrões abaixo e os da referência.
5. Escreva ou ajuste os testes no estilo do framework.

## Escolha de framework (projeto novo)

| Critério | Spring Boot | Quarkus | Micronaut | Jakarta EE |
| --- | --- | --- | --- | --- |
| Ecossistema e contratação | Maior | Médio | Menor | Grande em legado corporativo |
| Inicialização e memória | Boa com AOT cache / CDS; nativo possível | Muito boa; nativo de primeira classe | Muito boa (DI em compilação) | Depende do servidor |
| Modelo | Reflexão + AOT opcional | Build-time, CDI (ArC) | DI em compilação | Padrões da especificação |
| Quando preferir | Padrão do time, integrações amplas | Serverless e contêineres pequenos | Funções e microsserviços enxutos | Servidor de aplicação existente |

A escolha num projeto novo é decisão arquitetural registrada; meça inicialização e memória no seu caso antes de decidir por desempenho.

## Antipadrões comuns

- Injeção por campo (`@Autowired`, `@Inject` em campo): prefira construtor.
- Entidade de persistência exposta na API: use DTOs (`record`).
- Transação aberta durante chamada remota (HTTP, broker).
- `catch (Exception e)` que engole erro ou loga e continua.
- Pool de threads ou executor sem limite e sem nome; `@Async` sem executor dimensionado.
- Configuração lida com `@Value` espalhado em vez de classe de propriedades tipada e validada.
- `Optional` como parâmetro ou campo; `null` como retorno de coleção.
- Lógica em construtor de bean que acessa rede ou banco.

## Restrições

- Não troque o framework nem a versão do Java do projeto (isso é upgrade planejado).
- Não adote recurso em preview sem decisão do projeto.
- Não introduza biblioteca nova para um padrão que o framework já oferece.

## Contrato de saída

Código ou revisão com o padrão aplicado, a versão mínima de Java e do framework que ele exige, e os testes correspondentes.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/modern-java.md` | Records, sealed, pattern matching, Virtual Threads, structured concurrency |
| `references/spring-boot.md` | Projeto Spring Boot |
| `references/quarkus.md` | Projeto Quarkus |
| `references/micronaut.md` | Projeto Micronaut |
| `references/jakarta-ee.md` | Jakarta EE / MicroProfile em servidor de aplicação |
