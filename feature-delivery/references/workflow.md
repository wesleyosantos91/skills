# Workflow detalhado de entrega

Leia só a fase necessária. Pedido de planejamento ou simulação não autoriza implementação.

## Fase 1 — Intake

- Separe o que é pedido agora do que são possibilidades futuras.
- Consulte os requisitos nas seções relacionadas e procure uma especificação existente, sem presumir que exista.
- Identifique dependências, restrições, riscos e permissões (escrita, Git, ambientes).
- Não escolha regra de produto materialmente relevante por suposição.

## Fase 2 — Contrato e especificação

| Situação | Ação |
| --- | --- |
| Demanda coberta pelos requisitos aprovados | Referencie versão, seções e critérios; não copie o contrato inteiro |
| Demanda fora do escopo aprovado | Não implemente; prepare proposta de especificação só se autorizado e peça aprovação do novo escopo |
| Especificação já existe | Use-a; confira aprovação e mudanças de escopo |
| Ajuste pequeno que não exige especificação | Mantenha a rastreabilidade no relato |

Ao criar uma especificação a partir de um template do projeto:

1. Substitua todos os placeholders por informação real; registre pendências como pendências.
2. Ajuste links relativos à nova localização e confira que cada destino existe. Caminho futuro vai como texto, não como link.
3. Escolha o próximo ID pela regra do catálogo do projeto. Nunca reutilize IDs cancelados nem invente reservas.
4. Atualize o catálogo junto com a especificação.

Crie um documento de design só quando a complexidade justificar; ele não substitui um ADR.

## Fase 3 — Aprovação

Antes de implementar, confira: escopo aprovado, critérios de aceitação verificáveis, autorização específica, dependências tratadas e decisões arquiteturais necessárias. Se faltar algo material, descreva o impedimento e não implemente a parte dependente.

## Fase 4 — Planejamento técnico

- Siga a organização de código, a persistência e a stack adotadas pelo projeto e pelos ADRs aceitos. Não imponha padrões (Ports/Adapters, Use Cases) que o projeto não usa.
- Trocar tecnologia de persistência, fazer upgrade de runtime/framework ou introduzir framework estrutural exige decisão registrada em ADR e aprovação humana.
- Defina só os arquivos e componentes necessários, com responsabilidades, transações, riscos e verificações.

## Fase 5 — Implementação

- Inspecione os arquivos envolvidos e preserve trabalho preexistente.
- TDD quando apropriado, com evidências Red, Green e Refactor se fizer parte da tarefa.
- Critérios BDD são comportamentos verificáveis (sucesso, falha e limites); não exigem uma ferramenta específica.
- Mudança de escopo durante a implementação: registre e obtenha decisão antes de implementar.

## Fase 6 — Verificação

- Inspecione os scripts e a configuração reais antes de afirmar capacidades. Não apresente comandos futuros como operacionais.
- Execute o harness do projeto para mudanças funcionais, de testes, dependências, build ou configuração.
- Ligue cada critério de aceitação ao teste que o comprova. Um teste de contexto não comprova regra de negócio.
- Código de saída zero não prova testes inexistentes. Se o harness parar numa falha, as etapas seguintes são NOT RUN.
- Omitir uma etapa (por exemplo, testes de integração) só com autorização ou justificativa comunicada; o resultado é parcial.
- Para mudança só documental: revise o diff completo, links e exemplos; rode `git diff --check`.

Estados das verificações: PASS (executou e passou), FAIL (executou e falhou), SKIP (sem código elegível ou dependência ausente declarada), NOT RUN (não executado, com motivo). Só PASS comprova.

## Fase 7 — Documentação

Atualize especificação, catálogo e páginas técnicas impactadas, distinguindo planejado de disponível. Descreva só o que existe e foi verificado; o que é planejado fica marcado como tal.

## Fase 8 — Revisão e entrega

- Revise o diff completo, inclusive arquivos novos não rastreados.
- Relacione cada critério de aceitação à evidência; liste falhas, omissões, riscos e pendências com impacto.
- "Pronto para revisão" é diferente de **Concluída**.
- Commit, push, merge, rebase destrutivo e force-push só com autorização explícita. Antes de uma operação Git autorizada, confirme branch, escopo e diff preparado.

## Fase 9 — Transições de estado

Use os estados do catálogo do projeto ou, na falta dele, os de `feature-lifecycle.md`. Registre estado anterior, novo, data real, motivo, responsável e referência verificável. Passagem de tempo, testes aprovados ou publicação no Git não são aprovação humana.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Requisitos verificáveis e palavras-chave (MUST, SHOULD) | RFC 2119 e RFC 8174: https://www.rfc-editor.org/rfc/rfc8174 |
| Cenários BDD | Referência Gherkin: https://cucumber.io/docs/gherkin/reference/ |
| Mensagens de commit | Conventional Commits 1.0.0: https://www.conventionalcommits.org/en/v1.0.0/ |
