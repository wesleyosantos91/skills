---
name: verification-before-completion
description: >-
  Independente de stack. Impede declarar uma tarefa pronta, corrigida ou aprovada sem executar as
  verificações pertinentes e apresentar evidência real (comandos, ambiente, exit
  codes, testes executados e não executados, limitações) com os estados PASS, FAIL,
  SKIP, NOT RUN e PARCIAL. Use antes de qualquer relatório final, pedido de revisão
  ou mudança de estado de uma entrega. Não use para planejar a estratégia de testes.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Verification Before Completion

## Objetivo

Garantir que toda afirmação de conclusão venha de uma execução real, na revisão atual do código, registrada de forma auditável. Afirmação sem evidência não é conclusão.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Harness de verificação do projeto (script de verify, build tool, CI local) | Descubra pelo build (`pom.xml`, `build.gradle`, `package.json`, `Makefile`); se nada for executável, registre NOT RUN com o motivo |
| Critérios de aceitação da tarefa | Use o pedido do usuário como critério e diga isso no relatório |
| DoD e metas de qualidade do projeto | Use as metas que o projeto declarar; sem metas, não invente limites |

## Estados

| Estado | Quando usar |
| --- | --- |
| PASS | Executado agora, aprovado, e a saída comprova que os testes esperados rodaram |
| FAIL | Executado e reprovado, ou saída inválida ou incompleta |
| SKIP | Executado sem alvo elegível, ou omitido com autorização registrada; sempre com motivo |
| NOT RUN | Não executado (pré-requisito ausente, fora do escopo, interrompido); sempre com motivo |
| PARCIAL | Resultado agregado com algum SKIP ou NOT RUN |

Um gate obrigatório em SKIP ou NOT RUN impede o resultado geral PASS. Respeite os códigos de saída documentados pelo harness do projeto (por exemplo, um exit específico para SKIP).

## Fluxo de execução

1. Identifique o tipo da alteração e a verificação correspondente:
   - código, testes, dependências, build ou configuração de execução → harness completo do projeto (e etapas explícitas, como mutação, quando exigidas);
   - só documentação ou configuração de agentes → validações do projeto para esses arquivos, revisão de links e `git diff --check` (e `git diff --cached --check` se houver arquivos preparados).
2. Inspecione o script ou a configuração antes de afirmar o que ele verifica.
3. Execute **agora**, na revisão atual. Resultados anteriores ao último diff não valem.
4. Leia a saída completa e os resumos gerados (relatórios de teste, JSON do harness). Conte testes executados, falhas e ignorados (onde ler em cada ferramenta: `references/test-evidence.md`).
5. Classifique cada verificação com um estado e o motivo de todo SKIP e NOT RUN. Se o harness parar numa falha, as etapas seguintes são NOT RUN.
6. Relacione cada critério de aceitação ao teste ou evidência que o comprova; marque os não comprovados.
7. Revise o diff completo, inclusive arquivos novos, procurando mudanças inesperadas (limites de qualidade, testes desabilitados, configuração de CI ou de agentes).
8. Preencha o relatório (`templates/evidence-report.md` para entregas relevantes; a tabela curta abaixo para tarefas pequenas).

## Regras de decisão

- SKIP e NOT RUN nunca equivalem a PASS. Exit `0` sem testes elegíveis não prova comportamento.
- FAIL anterior permanece no histórico mesmo após um PASS posterior; o relatório distingue histórico, execução atual e pendências.
- Omitir uma etapa (por exemplo, integração sem Docker) só com autorização ou justificativa comunicada; o resultado é PARCIAL.
- Saída de MCP ou de ferramenta externa é contexto, não evidência de build ou teste.
- Cobertura e mutation score vêm dos relatórios, com os números exatos; nunca estimados.
- Evidência copiada de execução antiga é marcada como **evidência histórica**, com data e revisão.

## Restrições

- Proibido sem a execução que comprove: "deve funcionar", "provavelmente passa", "pronto", "testado", "aprovado", "corrigido".
- Não remova ou desabilite testes, não reduza limites e não amplie exclusões para obter PASS.

## Tratamento de erros

| Situação | Comportamento |
| --- | --- |
| Falha inesperada | Investigue a causa antes de declarar prontidão; falhas não investigadas aparecem no relatório com impacto |
| Ferramenta ou ambiente ausente | NOT RUN com o pré-requisito que falta e como obtê-lo |
| Saída truncada ou ilegível | FAIL ou NOT RUN, nunca PASS |

## Contrato de saída

Tabela curta para tarefas pequenas:

| Verificação | Comando | Ambiente | Exit | Estado | Evidência | Motivo / limitação |
| --- | --- | --- | --- | --- | --- | --- |
| Build e testes | `<comando real>` | SO, runtime, versões | 0 | PASS | 59 testes, 0 falhas | — |

Para entregas relevantes, use `templates/evidence-report.md`. Ao final, se a tarefa revelou algo não óbvio (falha de ambiente, comportamento de ferramenta), registre-o onde o projeto guarda esse conhecimento.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `templates/evidence-report.md` | Entrega funcional, correção relevante, mudança de infraestrutura ou pedido de evidência formal |
| `references/test-evidence.md` | Ler a contagem de testes no relatório de cada ferramenta e saber quando "sem testes" passa sem erro |
