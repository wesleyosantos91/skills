---
name: feature-delivery
description: >-
  Independente de stack. Orquestra o ciclo de entrega de uma funcionalidade, do contrato e da autorização
  às evidências e à revisão humana. Use para criar ou evoluir uma feature,
  implementar um requisito, corrigir o comportamento de uma funcionalidade ou
  validar critérios de aceitação de ponta a ponta. Não use para tarefas só
  documentais nem para revisar um diff isolado.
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
| Decisões arquiteturais | ADRs com status Aceita | Escolha técnica relevante → peça decisão com alternativas |
| Harness de verificação | script de verify do projeto, `mvn verify`, `make test`, CI | Descubra pelo build; informe o que não pôde ser executado |

As regras do projeto prevalecem sobre os padrões desta Skill quando forem mais restritivas.

## Fluxo de execução

Cada etapa é proporcional ao risco: mudança trivial registra a dispensa da etapa em uma linha.

1. **Intake:** classifique a demanda (nova funcionalidade, evolução, correção, refatoração, só documentação). Localize contrato, restrições, dependências e o escopo autorizado, inclusive permissões de escrita e de Git.
2. **Descoberta:** sem conhecimento confiável do projeto, leia build, estrutura de módulos, testes existentes, configuração e ADRs; registre fatos com evidência (arquivo e linha) e o que ficou como incógnita.
3. **Requisitos:** regra de negócio ou critério de aceite indefinido → pergunte, com as alternativas e o impacto de cada uma; não invente regra.
4. **Impacto:** liste o que a mudança toca (contratos de API e eventos, esquema de dados, transações, infraestrutura, fluxos críticos, consumidores) e o risco de cada item.
5. **Decisão:** escolha técnica sem decisão vigente, ou conflito com ADR → apresente alternativas com trade-offs e peça decisão; não implemente com base em decisão não aceita.
6. **Plano:** passos pequenos e verificáveis, com a estratégia de testes por critério de aceite. Riscos de segurança, desempenho, observabilidade ou migração de dados entram no plano como itens explícitos.
7. **Implementação:** só o trabalho autorizado, de preferência teste primeiro (teste que falha pelo motivo certo, código mínimo, refatoração com testes verdes). Menor solução que satisfaz o contrato; nada especulativo.
8. **Verificação:** rode o harness real do projeto (testes, build, gates) e registre cada verificação como PASS, FAIL, SKIP ou NOT RUN, com comando e saída resumida. Nada de "deve funcionar".
9. **Revisão e entrega:** ligue cada critério de aceite e item da DoD à evidência, revise o próprio diff (correção, segurança, testes, escopo), atualize a documentação impactada e prepare a revisão humana. Commit e PR só com autorização explícita.
10. **Aprendizado:** registre o que foi não óbvio (comportamento de ferramenta, falha de ambiente, decisão tomada) onde o projeto guarda esse conhecimento.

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
| Verificação reprovada | Investigue a causa raiz (reproduzir, isolar, hipótese, confirmar) antes de corrigir; preserve o FAIL no histórico mesmo após corrigir |
| Ambiente indisponível (Docker, banco, rede) | Registre como NOT RUN com o motivo; nunca omita em silêncio |

## Contrato de saída

Relato final com: escopo realizado; arquivos envolvidos; decisões e justificativas; cada critério de aceitação ligado à sua evidência; comandos executados e resultados reais (PASS, FAIL, SKIP, NOT RUN); verificações não executadas; limitações; decisões humanas pendentes; próximo estado proposto da feature.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/workflow.md` | Precisar do detalhe de uma fase (contrato, aprovação, verificação, revisão) |
| `references/feature-lifecycle.md` | O projeto não tiver catálogo próprio de estados, ou ao propor uma transição de estado |
| `references/definition-of-done.md` | O projeto não tiver DoD própria, ou ao avaliar uma exceção |
