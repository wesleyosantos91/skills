---
name: java-quality-gates
description: >-
  Exclusiva para projetos Java (Maven ou Gradle). Executa, interpreta e mantém os
  Quality Gates Java: Spotless, Checkstyle, JaCoCo (linhas e branches), PIT
  (mutation testing) e ArchUnit, com veredito GO/NO-GO. Use ao rodar ou relatar os
  gates Java, analisar mutantes sobreviventes, adotar os gates num projeto Java ou
  ajustar sua configuração. Não use em projetos de outras linguagens nem para
  reduzir limites.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Java Quality Gates

## Objetivo

Comprovar a qualidade de uma mudança **em projeto Java** com Spotless, Checkstyle, JaCoCo, PIT e ArchUnit, separando falha real, gate ausente e melhoria, sem nunca relaxar limites para passar.

## Escopo

- **Aplica-se a:** projetos Java com Maven (`pom.xml`) ou Gradle (`build.gradle`, `build.gradle.kts`), inclusive multi-módulo.
- **Não se aplica a:** outras linguagens. Para elas, não adapte esta Skill: informe que ela não cobre a stack.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| `pom.xml` ou `build.gradle` com os plugins | Reporte cada gate como ausente (não é falha) e ofereça adoção com `templates/` |
| Metas do projeto | Proponha 90% de linhas, 90% de branches e mutation score de 90%, registradas como proposta |
| Scripts de harness do projeto | Use os comandos Maven ou Gradle abaixo |
| Escopo (módulo, pacote) | Gate completo; para PIT em projeto grande, restrinja `targetClasses` |

## Gates

| Gate | Maven | Gradle | Relatório |
| --- | --- | --- | --- |
| Formatação (Spotless) | `./mvnw spotless:check` | `./gradlew spotlessCheck` | Console |
| Checkstyle | `./mvnw checkstyle:check` | `./gradlew checkstyleMain checkstyleTest` | `target/checkstyle-result.xml` |
| Testes + JaCoCo | `./mvnw verify` | `./gradlew test jacocoTestReport jacocoTestCoverageVerification` | `target/site/jacoco/jacoco.xml` |
| PIT | `./mvnw pitest:mutationCoverage` | `./gradlew pitest` | `target/pit-reports/**/mutations.xml` |
| ArchUnit | Roda como teste JUnit no `verify` | Roda no `test` | Relatório Surefire / Gradle |

Se o projeto tiver scripts de harness, prefira-os: eles podem combinar etapas e ter códigos de saída próprios (por exemplo, um código específico para SKIP).

## Fluxo de execução

1. Leia o build e liste quais gates estão configurados. Não presuma.
2. Execute cada gate configurado. PIT costuma ser etapa explícita e mais lenta.
3. Leia os relatórios (não só o exit code) e extraia os números exatos.
4. Classifique cada gate: PASS, FAIL, SKIP (sem código elegível), NOT RUN ou ausente.
5. Para FAIL, identifique causa e correção (`references/java-toolchain.md`).
6. Mutantes sobreviventes: `references/mutation-policy.md`.
7. Emita o veredito com comando, estado e saída resumida de cada gate.

## Regras de decisão

- **GO** só com todos os gates obrigatórios em PASS. Gate obrigatório em FAIL, SKIP ou NOT RUN é **NO-GO**.
- Gate ausente não é falha da mudança: relate e recomende adoção.
- SKIP por ausência de código elegível não comprova o gate. ArchUnit com `allowEmptyShould(true)` sem classes é N/A, não aprovação.
- Violação ArchUnit é defeito: corrija o código ou peça decisão arquitetural registrada em ADR.
- Multi-módulo: meta por módulo; a cobertura agregada não compensa um módulo abaixo da meta.
- Cobertura alta não prova bons testes; o mutation score mede a força das asserções.

## Restrições

- Proibido: reduzir limites, ampliar exclusões ou escopo para alcançar meta, `@Disabled`, suprimir regras, testes sem asserção relevante, declarar gate aprovado com SKIP ou NOT RUN.
- Mudança de versão, escopo, exclusão ou regra de gate é alteração de build: justificativa, revisão humana e commit `build(...)` ou `test(...)`.

## Tratamento de erros

| Situação | Comportamento |
| --- | --- |
| JaCoCo falha "sem dados" | Testes não rodaram com o agente na mesma execução; rode `verify`, não só `report` |
| PIT lento | Restrinja `targetClasses` e informe o escopo usado |
| Plugin incompatível com a versão do JDK | Confira a versão mínima em `references/java-toolchain.md`; registre a incompatibilidade e não troque a ferramenta sem decisão |

## Contrato de saída

```markdown
## Java Quality Gates — <branch ou revisão>

| Gate | Meta | Medido | Estado | Evidência |
| --- | --- | --- | --- | --- |
| Spotless | sem diferenças | — | PASS/FAIL/ausente | <comando> |
| Checkstyle | 0 violações | <n> | | |
| JaCoCo linhas | <meta> | <x%> | | <relatório> |
| JaCoCo branches | <meta> | <x%> | | |
| PIT | <meta> | <x%> | | <relatório> |
| ArchUnit | 0 violações | <n regras, m N/A> | | |

**Veredito: GO | NO-GO** — <motivo>
Mutantes sobreviventes relevantes: <lista com teste proposto>
Gates ausentes e recomendação: <lista>
```

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/java-toolchain.md` | Interpretar falhas, projetos multi-módulo, formatação com JDK recente, manutenção dos gates |
| `references/mutation-policy.md` | Analisar mutantes sobreviventes ou definir política de mutação |
| `templates/pom-quality-plugins.xml` | Adotar os gates num projeto Maven |
| `templates/checkstyle-java25.xml`, `templates/checkstyle-suppressions.xml` | Adotar Checkstyle |
| `templates/eclipse-java-formatter.xml` | Adotar Spotless com Eclipse JDT |
| `templates/ArchitectureTest.java` | Criar as primeiras regras ArchUnit |
