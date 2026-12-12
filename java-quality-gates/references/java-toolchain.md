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

## Formatação com JDK recente

`google-java-format` e `palantir-java-format` usam APIs internas do javac e podem quebrar numa versão nova do JDK; confirme o suporte na página de releases de cada um antes de adotá-los. O formatter Eclipse JDT (`templates/eclipse-java-formatter.xml`) não depende do javac. No Spotless, o `removeUnusedImports` usa o google-java-format por padrão: troque o engine para `cleanthat-javaparser-unnecessaryimport` (https://github.com/diffplug/spotless/tree/main/plugin-maven).

## JUnit 6

JUnit 6 foi lançado em 2025. ArchUnit tem módulo próprio (`archunit-junit6`, a partir da 1.5). Para o PIT, confirme na página do `pitest-junit5-plugin` o suporte à versão do JUnit do projeto antes de declarar o gate compatível.

## Manutenção

1. Nova regra ArchUnit: derive de um documento de arquitetura e cite a fonte no código.
2. Escopo do PIT e exclusões do JaCoCo, se repetidos em scripts do harness, ficam sincronizados com o build.
3. Depois de mudar a configuração de um gate, prove que ele ainda reprova violações: rode contra uma cópia com uma violação proposital e confirme o FAIL.
