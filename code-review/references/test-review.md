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
| Java | JUnit 5 | Testcontainers | PIT | ArchUnit |
| Python | pytest | pytest + Testcontainers | mutmut | import-linter |
| Go | `testing` (com `-race`) | Testcontainers for Go | — | — |
| Frontend | Jest / Vitest | Testing Library | Stryker | — |
| E2E | Playwright | | | |

## Saída

Liste testes faltantes com o risco que cada um cobriria e a severidade correspondente (ver `severity-matrix.md`). Para executar e medir cobertura e mutação em projetos Java, use a Skill `java-quality-gates`; em outras stacks, use as ferramentas do projeto.
