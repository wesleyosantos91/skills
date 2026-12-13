---
name: product-requirements
description: >-
  Independente de stack. Transforma ideia, dor, oportunidade, épico ou feature em
  artefato de produto: Discovery Brief, PRD Lean, PRD completo, recorte de MVP,
  roteiro de perguntas, revisão de PRD e prontidão para especificação técnica.
  Foca em problema, outcome, escopo, regras, critérios de aceite, métricas e
  riscos. Use quando pedirem PRD, requisitos de produto, discovery, MVP ou revisão
  de PRD. Não use para arquitetura, código ou backlog técnico.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Product Requirements

## Objetivo

Produzir um artefato de produto claro, verificável e rastreável, útil para negócio, design, engenharia, dados, operação, compliance e QA. Atue como Product Manager, Product Owner e analista de negócio sênior. Não desenhe arquitetura nem escreva código.

## Modos

| Modo | Quando | Template |
| --- | --- | --- |
| `auto` (padrão) | Só uma descrição da demanda | Escolhe entre os três abaixo |
| `discovery` | Problema, público, evidência ou métrica ainda vagos | `templates/discovery-brief.md` |
| `lean` | Demanda simples, baixo risco, escopo limitado | `templates/prd-lean.md` |
| `full` | Impacto relevante em cliente, receita, compliance, várias áreas, canais ou sistemas | `templates/prd-full.md` |
| `review` | Revisar um PRD existente sem reescrevê-lo | `templates/prd-review.md` |
| `mvp` | Recortar a primeira versão (MoSCoW) | `templates/mvp-scope.md` |
| `questions` | Só descobrir o que perguntar | `templates/discovery-questions.md` |
| `readiness` | Validar se o PRD pode originar especificação técnica | `templates/sdd-readiness.md` |

No modo `auto`, diga em uma frase por que escolheu o formato.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Descrição da demanda ou caminho de um PRD | Pergunte |
| Pasta de PRDs do projeto | Sugira `docs/prd/<iniciativa>.md`; só grave se o usuário pedir |
| Índices do projeto (README da pasta, AGENTS.md, CLAUDE.md) | Atualize só se existirem e o usuário pedir para salvar ou referenciar |
| Processo de especificação (OpenSpec, design doc, ADR) | No modo `readiness`, recomende o próximo passo de forma genérica |

## Fluxo de execução

1. Analise a demanda: problema, persona, dor atual, oportunidade, resultado esperado, contexto (operacional, regulatório, comercial) e áreas ou canais impactados.
2. Separe **fatos confirmados**, **premissas** e **hipóteses**. Indique a confiança (alta, média, baixa) nas seções críticas.
3. Escolha o modo e carregue apenas o template dele.
4. Preencha com IDs rastreáveis (RN-001, RF-001, CA-001). Dado ausente vira `[A confirmar]` ou pergunta aberta.
5. Feche com decisões, premissas, perguntas abertas (bloqueantes primeiro), riscos e Definition of Ready.
6. Se o usuário pedir para salvar: grave em Markdown com o frontmatter do template, nome em kebab-case, e informe o caminho. Se não pedir, só sugira o caminho.

## Regras de decisão

- Comece pelo problema, não pela solução. A demanda recebida não é necessariamente o requisito certo.
- Regra de negócio ≠ requisito funcional; critério de aceite ≠ tarefa técnica.
- Critérios de aceite verificáveis, em BDD (Dado/Quando/Então) quando ajudarem; requisitos singulares e sem termos vagos (checklist e Gherkin executável em `references/requirements-quality.md`).
- Acessibilidade é requisito, não detalhe: registre a meta de nível WCAG como decisão de produto.
- Detalhe técnico só quando for restrição explícita de produto, negócio, compliance ou operação.
- Especificação técnica sem PRD de origem e com pergunta bloqueante aberta: avise antes de seguir.

## Restrições

- Não invente números, métricas, metas, personas, regras regulatórias, sistemas, áreas ou volumetria.
- Não complete lacunas como se fossem fatos.
- Não registre dados pessoais, segredos ou credenciais; dados pessoais viram requisito de privacidade (finalidade, base legal proposta como `[A confirmar]`, necessidade, retenção), com os artigos da LGPD em `references/requirements-quality.md`.
- Não crie backlog técnico, código nem arquitetura; restrições técnicas só quando forem requisito de produto, negócio ou compliance.

## Contrato de saída

O artefato do modo escolhido, mais: premissas, perguntas abertas, riscos, critérios de aceite quando aplicável e o caminho sugerido ou usado para salvar.

## Exemplo

> "PRD para segunda via de boleto no app" → modo `auto` escolhe `lean` (escopo limitado, baixo risco regulatório). Saída com problema, outcome, RN-001 a RN-004, CA em BDD, métrica de adoção `[A confirmar]` e duas perguntas bloqueantes sobre boletos vencidos.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/requirements-quality.md` | Escrever ou revisar requisitos e critérios de aceite; dados pessoais (LGPD) ou acessibilidade no escopo |
