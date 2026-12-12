---
title: <nome da iniciativa>
status: draft
owner: <responsável ou [A confirmar]>
created_at: <AAAA-MM-DD ou [A confirmar]>
updated_at: <AAAA-MM-DD ou [A confirmar]>
prd_id: PRD-<nome-em-kebab-case>
related_specs: []
---

# PRD: <nome da iniciativa>

## 1. Resumo executivo

Explique em poucas linhas o que será criado, para quem, por que isso importa e qual resultado se espera.

## 2. Contexto

Descreva o cenário atual, a origem da demanda e o problema observado.

Inclua:

* situação atual
* dor principal
* impacto para usuário, operação ou negócio
* evidências disponíveis
* áreas ou canais envolvidos

## 3. Classificação da demanda

Classifique a demanda como uma ou mais opções:

* Ideia inicial
* Dor ou problema observado
* Oportunidade de negócio
* Demanda regulatória
* Feature já solicitada
* Épico de produto
* Melhoria operacional
* Experimento
* Requisito de parceiro/fornecedor

Explique a classificação.

## 4. Evidências e sinais da demanda

| Evidência | Fonte | O que indica | Impacto | Grau de confiança |
| --------- | ----- | ------------ | ------- | ----------------- |

Se não houver evidência suficiente, use `[A confirmar]`.

## 5. Problema de negócio

Use o formato:

Atualmente, <persona/área/sistema> enfrenta <problema>, causando <impacto>. Precisamos resolver isso para alcançar <resultado esperado>.

## 6. Outcome esperado

Inclua:

* resultado de negócio esperado
* comportamento do usuário que precisa mudar
* comportamento operacional que precisa mudar
* métrica que comprova a mudança
* prazo ou janela de observação

## 7. Objetivos do produto

Liste objetivos claros, mensuráveis e orientados a resultado.

Cada objetivo deve responder:

* O que queremos melhorar?
* Para quem?
* Como saberemos que deu certo?

## 8. Não objetivos

Liste explicitamente o que está fora do escopo.

## 9. Personas e stakeholders

Liste:

* usuários finais
* usuários internos
* áreas de negócio
* operação
* atendimento
* jurídico/compliance, se aplicável
* engenharia
* analytics/dados
* parceiros externos, se houver

Para cada um, descreva:

* interesse
* dor
* expectativa
* impacto da mudança

## 10. Jornada atual

Descreva como o processo funciona hoje.

Inclua:

* passos atuais
* canais envolvidos
* pontos de fricção
* exceções comuns
* impactos negativos
* dependência manual, se existir

## 11. Jornada proposta

Descreva como o processo deverá funcionar após a entrega.

Inclua:

* novo fluxo esperado
* entradas
* saídas
* decisões de negócio
* exceções
* mensagens ou comunicações ao usuário
* impacto operacional

## 12. Decisões de produto

| Decisão | Motivo | Alternativas consideradas | Trade-off | Dono provável | Status |
| ------- | ------ | ------------------------- | --------- | ------------- | ------ |

Status possíveis:

* tomada
* proposta
* pendente

## 13. Priorização

Classifique as capacidades usando:

* Must have
* Should have
* Could have
* Won't have agora

Para cada item, informe:

* valor de negócio
* urgência
* risco de não fazer
* complexidade percebida
* dependência
* justificativa

## 14. Requisitos de negócio

Use IDs RN-001, RN-002, RN-003.

Para cada requisito:

### RN-001 — <nome do requisito>

Descrição:
<o que precisa acontecer do ponto de vista do negócio>

Regra: <regra objetiva>

Motivação:
<por que isso é necessário>

Critério de aceite:
<como validar que está correto>

Exceções:
<cenários alternativos ou impeditivos>

Nível de confiança:
<alto, médio ou baixo>

## 15. Requisitos funcionais

Use IDs RF-001, RF-002, RF-003.

Cada requisito funcional deve conter:

* ação do usuário ou sistema
* condição
* resultado esperado
* regras aplicáveis
* mensagens ou estados relevantes
* exceções
* nível de confiança

## 16. Requisitos não funcionais de produto

Inclua apenas NFRs relevantes para a experiência e operação do produto.

Considere:

* disponibilidade esperada
* tempo de resposta esperado
* acessibilidade
* usabilidade
* rastreabilidade
* auditabilidade
* segurança do usuário
* privacidade/LGPD
* retenção de dados
* suporte operacional
* volumetria esperada
* impacto em atendimento

Não transforme esta seção em desenho técnico.

## 17. Dados necessários

| Dado | Origem | Uso | Obrigatório? | Sensibilidade | Validação | Retenção | Nível de confiança |
| ---- | ------ | --- | ------------ | ------------- | --------- | -------- | ------------------ |

Para cada dado, informe:

* nome conceitual
* origem
* uso
* obrigatoriedade
* sensibilidade
* regra de validação
* retenção, se aplicável
* nível de confiança

## 18. Regras de negócio detalhadas

Use IDs RB-001, RB-002, RB-003.

Cada regra deve ser escrita de forma objetiva, verificável e sem ambiguidade.

Exemplo:

RB-001: O cliente só poderá avançar se possuir cadastro ativo.
RB-002: Caso o cadastro esteja pendente, o sistema deve bloquear a solicitação e orientar regularização.
RB-003: A solicitação deve permanecer disponível para consulta por 90 dias.

## 19. User stories

Crie user stories no formato:

Como <persona>,
quero <ação/capacidade>,
para <benefício/resultado>.

Para cada user story, inclua:

* prioridade
* valor de negócio
* dependências
* critérios de aceite

## 20. Critérios de aceite

Use formato BDD:

Dado <contexto>
Quando <ação>
Então <resultado esperado>

Os critérios devem cobrir:

* cenário feliz
* erro de validação
* ausência de dados
* permissão negada
* indisponibilidade de dependência
* cancelamento ou reversão, se aplicável
* auditoria ou registro, se aplicável

## 21. Métricas de sucesso

Inclua:

* métrica principal
* métricas secundárias
* baseline atual, se conhecido
* meta esperada
* período de medição
* fonte dos dados

Exemplos:

* redução de tempo médio de atendimento
* aumento de conversão
* redução de abandono
* redução de chamados
* redução de erro operacional
* aumento de autosserviço
* redução de retrabalho

## 22. Dependências

Liste dependências de:

* áreas de negócio
* jurídico/compliance
* design/UX
* engenharia
* dados/analytics
* sistemas internos
* parceiros externos
* fornecedores
* aprovações
* campanhas ou comunicação

Classifique como:

* bloqueante
* importante
* desejável

## 23. Riscos de produto e negócio

Para cada risco, informe:

* risco
* impacto
* probabilidade
* mitigação
* plano de contingência

Considere riscos como:

* baixa adoção
* entendimento incorreto do usuário
* impacto operacional
* aumento de chamados
* regra regulatória mal interpretada
* dependência externa
* inconsistência de dados
* conflito com processo atual

## 24. Premissas

### Fatos confirmados

### Premissas

### Hipóteses

## 25. Perguntas abertas

| Pergunta | Classificação | Por que importa | Responsável provável |
| -------- | ------------- | --------------- | -------------------- |

Classificação:

* bloqueante
* importante
* desejável

## 26. Escopo da primeira versão

Defina o MVP ou primeira entrega.

Inclua:

* o que entra
* o que fica para depois
* por que esse recorte faz sentido
* valor entregue na primeira versão
* risco de lançar somente esse recorte

## 27. Plano de validação

Inclua:

* revisão com negócio
* revisão com UX
* revisão com engenharia
* revisão com jurídico/compliance, se aplicável
* validação com usuários, se aplicável
* protótipo, se necessário
* critérios para considerar o PRD aprovado

## 28. Definition of Ready

A demanda só estará pronta para engenharia quando:

* problema de negócio estiver claro
* personas estiverem definidas
* escopo e fora de escopo estiverem documentados
* regras de negócio estiverem numeradas
* critérios de aceite estiverem verificáveis
* dependências bloqueantes estiverem resolvidas
* métricas de sucesso estiverem definidas
* riscos principais tiverem mitigação
* perguntas bloqueantes estiverem respondidas

## 29. Checklist de qualidade do PRD

| Critério | Status | Observação |
| -------- | ------ | ---------- |

Critérios:

* O problema está claro antes da solução?
* Existe resultado de negócio esperado?
* As personas estão definidas?
* A jornada atual mostra a dor real?
* A jornada proposta resolve a dor sem pular regra de negócio?
* O escopo da primeira versão está justificado?
* Os não objetivos evitam interpretações erradas?
* Cada requisito de negócio é verificável?
* Cada requisito funcional tem condição, ação e resultado esperado?
* As regras de negócio estão numeradas e sem ambiguidade?
* Os critérios de aceite cobrem cenário feliz e exceções?
* As métricas têm baseline, meta, período e fonte?
* As dependências bloqueantes estão explícitas?
* Os riscos têm mitigação e contingência?
* As premissas estão separadas de fatos confirmados?
* As perguntas bloqueantes impedem ou não a engenharia de começar?
* O documento evita solução técnica prematura?
* O PRD está pronto para negócio, UX, engenharia e QA revisarem?

Status possíveis:

* OK
* Parcial
* Ausente
* Crítico
