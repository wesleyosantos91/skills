# Estratégia de testes proporcional ao risco

A estratégia diz **o que** testar e **por quê**. Testes existem para detectar regressões reais, não para elevar números: teste sem asserção sobre comportamento não é aceito.

| Risco da mudança | Testes esperados |
| --- | --- |
| Regra de negócio nova ou alterada | Unitários com sucesso, falha e limites; cenários dos critérios de aceite |
| Contrato HTTP ou de evento | Teste de contrato ou de integração da borda (status, corpo, erro, schema); compatibilidade retroativa quando exigida |
| Persistência, migração, transação | Integração contra o banco real; constraints, concorrência e rollback |
| Fronteira arquitetural | Testes de arquitetura conforme as regras aceitas |
| Concorrência e idempotência | Execução concorrente controlada; reprocessamento de mensagens |
| Falha de dependência | Testes negativos: timeout, erro do serviço externo, dado inválido, retry e circuito |
| Desempenho exigido | Protocolo de medição (baseline, carga, critério), não teste unitário |
| Correção de defeito | Teste de regressão que falha antes da correção |
| Refatoração | Testes existentes verdes antes e depois; testes de caracterização se faltarem |
| Segurança | Testes de autorização por recurso, validação de entrada, ausência de dados sensíveis em logs e respostas |

## Regras

- Comece pelo nível mais barato que prova o comportamento; suba só quando o risco exigir (integração para SQL e transação, não para regra pura).
- Siga as convenções de nome e execução do projeto (por exemplo, `*Test` e `*IT` em Java).
- Os limites de cobertura e mutação do projeto não mudam por causa da tarefa.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Cenários BDD | https://cucumber.io/docs/gherkin/reference/ |
| Testes com dependências reais | https://testcontainers.com/ |
| Testes de contrato | https://docs.pact.io/ e https://docs.spring.io/spring-cloud-contract/reference/ |
