---
name: tdd-workflow
description: >-
  Independente de stack; referência de convenções para Java (JUnit 5, Surefire,
  Failsafe, Testcontainers). Conduz o ciclo Red, Green e Refactor com evidência de
  cada fase, escolhe o nível de teste de cada comportamento e gera testes a partir
  de critérios de aceite. Use ao implementar regra de negócio, critério BDD,
  correção de defeito ou contrato HTTP. Não use para mudanças só de documentação ou
  de configuração sem comportamento testável.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# TDD Workflow

## Objetivo

Fazer cada comportamento nascer de um teste que falha pelo motivo certo, com a evidência de cada fase registrada.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Comportamento esperado (critério de aceite, cenário BDD, defeito reproduzido) | Peça; sem comportamento definido não há teste a escrever |
| Convenções de teste do projeto (sufixos, pastas, comandos de unidade e integração) | Descubra pelo build e pelos testes existentes; em Java, veja `references/java-testing.md` |
| Ferramentas já usadas (frameworks, Testcontainers, mocks) | Use as existentes; não introduza outra sem motivo |

## Ciclo

1. **Red:** teste para **um** comportamento. Execute e confirme que falha pelo motivo esperado (asserção), não por erro de compilação ou configuração. Registre comando e saída resumida.
2. **Green:** o mínimo de código de produção para passar. Execute o teste e os vizinhos afetados.
3. **Refactor:** melhore nomes, duplicação e estrutura sem mudar comportamento, com testes verdes antes e depois.
4. Repita para o próximo comportamento: sucesso, erros, limites e concorrência quando aplicável.

## Escolha do nível de teste

| Comportamento | Nível preferido |
| --- | --- |
| Invariante de domínio, cálculo, validação pura | Unitário, sem framework nem I/O |
| Coordenação entre componentes | Unitário com dublês simples; integração se a transação for o comportamento |
| SQL, constraint, migração | Integração com banco real (Testcontainers ou equivalente) |
| Contrato HTTP, status, corpo de erro | Teste da camada web ou ponta a ponta |
| Contrato entre serviços | Teste de contrato (provider com stubs, consumer-driven ou validação por OpenAPI) |

## Regras de decisão

- Nomeie o teste pelo comportamento (`deveRejeitarCodigoDuplicado` ou `shouldRejectDuplicateCode`, conforme o projeto).
- Uma razão para falhar por teste; asserções sobre o resultado observável, não sobre detalhes internos.
- Mocks só nas fronteiras (rede, relógio, aleatoriedade); não mocke o que você controla e pode usar de verdade.
- Teste que nunca falhou não prova nada: veja-o falhar ao menos uma vez.
- Mutantes sobreviventes indicam asserções fracas a reforçar no Refactor (em Java, PIT).

## Restrições

- Não escreva o código antes do teste quando TDD fizer parte da tarefa.
- Não ajuste a asserção para aceitar o comportamento errado.
- Não desabilite, remova nem enfraqueça testes para obter sucesso.
- Não declare Red ou Green sem ter executado o teste.

## Contrato de saída

Por comportamento: teste criado, saída do Red (motivo da falha), saída do Green, refatorações feitas, e a execução final da suíte afetada com estado (PASS, FAIL, SKIP, NOT RUN).

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/java-testing.md` | Projeto Java: convenções de nome, Surefire e Failsafe, Testcontainers, slices do Spring |
