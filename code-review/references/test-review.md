# Revisão de testes

## Perguntas

- Cada comportamento novo ou corrigido tem um teste que falharia sem a mudança?
- Os testes cobrem sucesso, erro, limites e comportamento sob falha (timeout, indisponibilidade, duplicidade)?
- O nível do teste é adequado: unidade para regra, integração para persistência e mensageria, contrato para API, ponta a ponta só para fluxos críticos?
- As asserções verificam valores e efeitos, não apenas que nada lançou exceção?
- Há dependência de ordem, relógio, rede ou dado compartilhado que torne o teste instável?
- Mocks escondem o comportamento que deveria ser provado (por exemplo, mockar o repositório num teste de consulta)?
- Testes removidos, ignorados ou com asserções enfraquecidas no diff?

## Ferramentas comuns por stack

| Stack | Unidade | Integração | Mutação | Arquitetura |
| --- | --- | --- | --- | --- |
| Java | JUnit (Jupiter 5 ou 6) | Testcontainers | PIT | ArchUnit |
| Python | pytest | pytest + Testcontainers | mutmut | import-linter |
| Go | `testing` (com `-race`) | Testcontainers for Go | — | — |
| Frontend | Jest / Vitest | Testing Library | Stryker | — |
| E2E | Playwright | | | |

## Saída

Liste testes faltantes com o risco que cada um cobriria e a severidade correspondente (ver `severity-matrix.md`). Para números de cobertura e mutação, execute as ferramentas do projeto (em Java: JaCoCo e PIT) e leia os relatórios.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Recursos de teste (JUnit, parametrizados, extensões) | https://docs.junit.org/current/user-guide/ |
| Mutation testing | https://pitest.org/ |
| Testes no Spring | https://docs.spring.io/spring-boot/reference/testing/ |
| Python | pytest: https://docs.pytest.org/ ; mutmut: https://mutmut.readthedocs.io/ ; import-linter: https://import-linter.readthedocs.io/ |
| Go | Detector de corrida: https://go.dev/doc/articles/race_detector ; Testcontainers: https://golang.testcontainers.org/ |
| Frontend e E2E | Vitest: https://vitest.dev/ ; Testing Library: https://testing-library.com/ ; Stryker: https://stryker-mutator.io/ ; Playwright: https://playwright.dev/ |
