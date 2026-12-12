# Ferramental dos Java Quality Gates

## Interpretação

- **JaCoCo sem `.exec`:** os testes não rodaram com o agente na mesma execução. Rode `verify`, não só `report`.
- **PIT `NO_COVERAGE`:** código não exercitado pelos testes unitários. O PIT, por padrão, não executa testes de integração (`*IT`).
- **ArchUnit com `allowEmptyShould(true)`:** sem classes elegíveis, a regra passa vazia. Relate como N/A ("8 regras, 3 N/A"), nunca como aprovação.
- **ArchUnit sem nenhuma regra aplicável executada:** trate como SKIP e investigue.
- **Checkstyle em código gerado:** suprima por caminho (`generated/`, `target/`), não por regra global.

## Projetos multi-módulo

- Cobertura agregada: módulo dedicado com dependência de todos os módulos e o goal `jacoco:report-aggregate` na fase `verify`. Evidência: `poc-multi-module-arch-hexagonal-springboot` (`infrastructure/coverage/pom.xml`).
- Política recomendada: meta **por módulo**, sem compensação entre módulos. O agregado serve para visão geral, não para aprovação. Código gerado fica fora da meta, com exclusão declarada.
- PIT em multi-módulo: rode por módulo (ou com o plugin agregador) e registre o escopo de cada execução.

## Formatação com JDK recente

O kit de origem registrou que `google-java-format` e Palantir quebravam no JDK 25 por depender de internals do javac, e adotou o formatter Eclipse JDT (`templates/eclipse-java-formatter.xml`). Reavalie a cada versão do formatter. Escolha um formatter e mantenha-o: misturar gera ruído de diff.

## Manutenção

1. Nova regra ArchUnit: derive de um documento de arquitetura e cite a fonte no código.
2. Escopo do PIT e exclusões do JaCoCo, se repetidos em scripts do harness, ficam sincronizados com o build.
3. Depois de mudar a configuração de um gate, prove que ele ainda reprova violações: rode contra uma cópia com uma violação proposital e confirme o FAIL.
