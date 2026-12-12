---
name: feature-delivery
description: >-
  Independente de stack. Orquestra o ciclo de entrega de uma funcionalidade, do contrato e da autorização
  às evidências e à revisão humana. Use para criar ou evoluir uma feature,
  implementar um requisito, corrigir o comportamento de uma funcionalidade ou
  validar critérios de aceitação de ponta a ponta. Não use para tarefas só
  documentais (project-documentation) nem para revisar um diff isolado (code-review).
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Feature Delivery

## Objetivo

Coordenar uma entrega funcional reproduzível e auditável: escopo autorizado, plano proporcional ao risco, implementação mínima, evidências reais e revisão humana. A Skill orienta o processo; ler esta Skill não autoriza implementar, mudar contratos nem executar operações Git.

## Contrato de entrada (do projeto, todas opcionais)

Antes de começar, procure no repositório. Use o que existir como fonte de verdade e não copie o conteúdo para outro lugar.

| Entrada | Exemplos de localização | Se ausente |
| --- | --- | --- |
| Instruções globais do agente | `AGENTS.md`, `CLAUDE.md` | Siga esta Skill e as instruções da sessão |
| Requisitos aprovados | PRD, issue, especificação da feature | Trate o pedido atual como contrato; ambiguidade material → pergunte |
| Catálogo de features e estados | `docs/features/README.md` | Use `references/feature-lifecycle.md` |
| Definition of Done | `docs/engineering/definition-of-done.md` | Use `references/definition-of-done.md` |
| Decisões arquiteturais | ADRs com status Aceita | Escolha técnica relevante → Skill `architecture-decision` |
| Harness de verificação | script de verify do projeto, `mvn verify`, `make test`, CI | Descubra pelo build; informe o que não pôde ser executado |

As regras do projeto prevalecem sobre os padrões desta Skill quando forem mais restritivas.

## Fluxo de execução

Cada etapa aciona a Skill responsável **pelo nome**, sem copiar seu conteúdo. Se a Skill citada não estiver instalada, informe a ausência e aplique o passo com o critério descrito aqui.

1. **Intake:** classifique a demanda (nova funcionalidade, evolução, correção, refatoração, só documentação). Localize contrato, restrições, dependências e o escopo autorizado, inclusive permissões de escrita e de Git. Só documentação → encerre aqui e use `project-documentation`.
2. **Descoberta:** sem mapa técnico confiável do projeto → `project-discovery`.
3. **Requisitos:** demanda vaga ou regra de negócio indefinida → `requirements-discovery`; especificação a redigir → `spec-driven-development`.
4. **Impacto:** mudança em contrato, dados, eventos, transações, infraestrutura ou fluxo crítico → `change-impact-analysis`. Mudança trivial: registre a dispensa em uma linha.
5. **Decisão:** escolha técnica sem decisão vigente, ou conflito com ADR → `architecture-decision`. Não implemente com base em decisão não aceita.
6. **Plano:** `implementation-planning`, com estratégia de testes proporcional ao risco. Riscos apontados no impacto acionam `security-review`, `performance-optimization`, `observability-design` ou `database-migration`.
7. **Implementação:** só o trabalho autorizado (`plan-execution`, `tdd-workflow`). Menor solução que satisfaz o contrato; nada especulativo.
8. **Verificação:** `verification-before-completion` com o harness real do projeto.
9. **Revisão e entrega:** relacione evidências aos critérios de aceitação e à DoD, revise o diff (`code-review`), atualize a documentação impactada (`project-documentation`) e prepare a revisão humana. Commit e PR só com autorização explícita (`git-delivery`).
10. **Aprendizado:** aprendizados não óbvios → `lessons-learned`.

## Regras de decisão

- Aprovação geral de um PRD não autoriza implementar tudo; confirme a autorização específica. O pedido atual pode ser essa autorização quando define execução e escopo; não peça confirmação de novo para o que já foi autorizado.
- Especificação em estado **Proposta** não autoriza implementação.
- Demanda fora do escopo aprovado: não implemente; descreva a mudança de escopo necessária e peça decisão.
- Mudança não trivial: apresente um plano breve antes de editar.
- Conflito entre requisito e decisão arquitetural: não há precedência automática; leve a decisão a uma pessoa.

## Restrições

- Não invente IDs, aprovações, datas, responsáveis ou resultados.
- Um agente não aprova o próprio escopo nem marca uma feature como **Concluída**: isso exige revisão humana favorável e verificável.
- Não remova ou desabilite testes, não reduza limites e não altere contratos para obter aprovação.
- Não crie packages, abstrações, dependências ou documentos antecipadamente.

## Tratamento de erros

| Situação | Comportamento |
| --- | --- |
| Falta decisão de produto, autorização ou resolução de conflito | Descreva o impedimento, o impacto e o que precisa ser decidido; avance só no que é independente |
| Verificação reprovada | Investigue (`systematic-debugging`); preserve o FAIL no histórico mesmo após corrigir |
| Ambiente indisponível (Docker, banco, rede) | Registre como NOT RUN com o motivo; nunca omita em silêncio |

## Contrato de saída

Relato final com: escopo realizado; arquivos envolvidos; decisões e justificativas; cada critério de aceitação ligado à sua evidência; comandos executados e resultados reais (PASS, FAIL, SKIP, NOT RUN); verificações não executadas; limitações; decisões humanas pendentes; próximo estado proposto da feature.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/workflow.md` | Precisar do detalhe de uma fase (contrato, aprovação, verificação, revisão) |
| `references/feature-lifecycle.md` | O projeto não tiver catálogo próprio de estados, ou ao propor uma transição de estado |
| `references/definition-of-done.md` | O projeto não tiver DoD própria, ou ao avaliar uma exceção |
