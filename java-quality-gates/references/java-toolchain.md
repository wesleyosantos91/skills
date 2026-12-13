# Ferramental dos Java Quality Gates

## Interpretação

- **JaCoCo sem `.exec`:** os testes não rodaram com o agente na mesma execução. Rode `verify`, não só `report`.
- **PIT `NO_COVERAGE`:** código não exercitado pelos testes que o PIT executou. O PIT não distingue testes de integração: roda todo teste que casar com `targetTests`. Para tirá-los, use `excludedTestClasses` com padrão de nome de classe (`**.*IT`), não de caminho de arquivo.
- **Checkstyle falha ao analisar sintaxe nova** (records, pattern matching): o `maven-checkstyle-plugin` traz uma versão antiga do Checkstyle; declare `com.puppycrawl.tools:checkstyle` atual como dependência do plugin (https://maven.apache.org/plugins/maven-checkstyle-plugin/examples/upgrading-checkstyle.html).
- **ArchUnit com `allowEmptyShould(true)`:** sem classes elegíveis, a regra passa vazia. Relate como N/A ("8 regras, 3 N/A"), nunca como aprovação.
- **ArchUnit sem nenhuma regra aplicável executada:** trate como SKIP e investigue.
- **Checkstyle em código gerado:** suprima por caminho (`generated/`, `target/`), não por regra global.

## Projetos multi-módulo

- Cobertura agregada: módulo dedicado com dependência de todos os módulos e o goal `jacoco:report-aggregate` na fase `verify`. Documentação: https://www.jacoco.org/jacoco/trunk/doc/report-aggregate-mojo.html.
- Política recomendada: meta **por módulo**, sem compensação entre módulos. O agregado serve para visão geral, não para aprovação. Código gerado fica fora da meta, com exclusão declarada.
- PIT em multi-módulo: rode por módulo (ou com o plugin agregador) e registre o escopo de cada execução.

## Versões mínimas por JDK

Verificado em 12/12/2026. Versão de bytecode nova sem suporte na ferramenta costuma aparecer como erro de instrumentação, cobertura zerada ou build falhando.

| Ferramenta | Java 25 | Fonte |
| --- | --- | --- |
| JaCoCo | 0.8.14 ou superior (suporte oficial; a 0.8.13 era experimental). Java 26: 0.8.15; Java 27: 0.8.16 | https://www.jacoco.org/jacoco/trunk/doc/changes.html |
| Gradle | 9.1.0 ou superior para rodar e para toolchain Java 25 | https://docs.gradle.org/current/userguide/compatibility.html |
| PIT | Sem versão mínima declarada; a 1.25.8 corrigiu mutadores de `BigDecimal`/`BigInteger` no Java 25 e a 1.30.1 atualizou o ASM. Use a linha 1.30 e confirme no relatório | https://github.com/hcoles/pitest/releases |
| Checkstyle | Fixe a versão atual como dependência do plugin (abaixo) | https://checkstyle.org/releasenotes.html |

## Formatação com JDK recente

Verificado em 12/12/2026. Diferencie duas perguntas: o formatter **roda** no JDK do build (runtime) e o formatter **entende** a sintaxe usada no código (linguagem). Respeite o formatter já adotado pelo projeto; troca de formatter é decisão registrada.

| Formatter | Situação com Java 25 | Estado |
| --- | --- | --- |
| google-java-format | A 1.34.0 adicionou suporte a Instance Main Methods (JEP 512); use-a como versão **mínima** recomendada em projetos Java 25 com esse recurso (não é a mais recente: a linha 2.x já existe) | Suporte oficial (release notes) |
| palantir-java-format | Roda no JDK 25 (a issue #1701 afirma que o erro de runtime foi corrigido na 2.71.0); não formata compact source files / instance `main` da JEP 512, falha reproduzida até a 2.103.0 (issue #1701, aberta) | Compatibilidade parcial |
| Eclipse JDT (`templates/eclipse-java-formatter.xml`) | Não depende das APIs internas do javac | Valide com o código do projeto |

- Spotless: confira a versão do plugin usada pelo projeto e a versão do formatter que ela fixa (o Spotless permite declarar a versão do google-java-format e do palantir). A verificação é rodar `spotless:check` no código real, inclusive em arquivos com a sintaxe nova.
- O `removeUnusedImports` do Spotless usa o google-java-format por padrão: com outro formatter, troque o engine para `cleanthat-javaparser-unnecessaryimport` (https://github.com/diffplug/spotless/tree/main/plugin-maven).
- Fontes: https://github.com/google/google-java-format/releases, https://github.com/palantir/palantir-java-format/releases, https://github.com/palantir/palantir-java-format/issues/1701.

## JUnit 6

Verificado em 12/12/2026.

- **ArchUnit:** módulo próprio `archunit-junit6` a partir da 1.5 (suporte oficial).
- **PIT:** sem suporte oficial declarado ao JUnit 6. O README do `pitest-junit5-plugin` não cita JUnit 6, e a issue #113 (pedido de suporte à JUnit Platform 6) segue aberta. Configuração candidata para validar: `pitest-maven` 1.30.0 ou posterior da linha 1.30 (a 1.30.2 era a mais recente) com `pitest-junit5-plugin` 1.2.3 (citada no README; a página de releases mostrava a 1.2.2). Estado: **não validado** até o projeto executar.
- **Validação obrigatória antes de declarar o gate:** rode os testes e o PIT e confirme no relatório que (1) os testes foram descobertos (número de testes > 0 e igual ao do Surefire no escopo), (2) os mutantes foram gerados e mortos por testes (não só `NO_COVERAGE`), (3) o `mutations.xml` foi gerado. Sem isso, o gate fica NOT RUN.
- Não rebaixe o JUnit para fazer o PIT funcionar; registre a incompatibilidade e peça decisão.
- Fontes: https://github.com/pitest/pitest-junit5-plugin, https://github.com/hcoles/pitest/releases, https://github.com/TNG/ArchUnit/releases.

## Manutenção

1. Nova regra ArchUnit: derive de um documento de arquitetura e cite a fonte no código.
2. Escopo do PIT e exclusões do JaCoCo, se repetidos em scripts do harness, ficam sincronizados com o build.
3. Depois de mudar a configuração de um gate, prove que ele ainda reprova violações: rode contra uma cópia com uma violação proposital e confirme o FAIL.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Spotless (Maven e Gradle) | https://github.com/diffplug/spotless |
| Checkstyle (checks, versões) | https://checkstyle.org/ |
| JaCoCo (goals, agregação) | https://www.jacoco.org/jacoco/trunk/doc/ |
| PIT | https://pitest.org/ |
| ArchUnit | https://www.archunit.org/userguide/html/000_Index.html |
