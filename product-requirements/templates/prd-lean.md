---
title: <nome da iniciativa>
status: draft
owner: <responsável ou [A confirmar]>
created_at: <AAAA-MM-DD ou [A confirmar]>
updated_at: <AAAA-MM-DD ou [A confirmar]>
prd_id: PRD-<nome-em-kebab-case>
related_specs: []
---

# PRD Lean: <nome da iniciativa>

## 1. Resumo executivo

Explique em poucas linhas o que será criado, para quem, por que isso importa e qual resultado se espera.

## 2. Problema de negócio

Use o formato:

Atualmente, <persona/área/sistema> enfrenta <problema>, causando <impacto>. Precisamos resolver isso para alcançar <resultado esperado>.

## 3. Outcome esperado

Inclua:

* resultado de negócio esperado
* comportamento do usuário que precisa mudar
* comportamento operacional que precisa mudar
* métrica que comprova a mudança
* prazo ou janela de observação

## 4. Objetivos do produto

Liste objetivos claros, mensuráveis e orientados a resultado.

Cada objetivo deve responder:

* O que queremos melhorar?
* Para quem?
* Como saberemos que deu certo?

## 5. Não objetivos

Liste explicitamente o que está fora do escopo.

## 6. Personas e stakeholders

Para cada persona ou stakeholder, descreva:

* interesse
* dor
* expectativa
* impacto da mudança

## 7. Jornada atual

Inclua:

* passos atuais
* canais envolvidos
* pontos de fricção
* exceções comuns
* impactos negativos
* dependência manual, se existir

## 8. Jornada proposta

Inclua:

* novo fluxo esperado
* entradas
* saídas
* decisões de negócio
* exceções
* mensagens ou comunicações ao usuário
* impacto operacional

## 9. Escopo da primeira versão

Inclua:

* o que entra
* o que fica para depois
* por que esse recorte faz sentido
* valor entregue na primeira versão
* risco de lançar somente esse recorte

## 10. Requisitos de negócio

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

## 11. Requisitos funcionais

Use IDs RF-001, RF-002, RF-003.

Cada requisito funcional deve conter:

* ação do usuário ou sistema
* condição
* resultado esperado
* regras aplicáveis
* mensagens ou estados relevantes
* exceções
* nível de confiança

## 12. Critérios de aceite BDD

Use:

Dado <contexto>
Quando <ação>
Então <resultado esperado>

Cubra:

* cenário feliz
* erro de validação
* ausência de dados
* permissão negada
* indisponibilidade de dependência
* cancelamento ou reversão, se aplicável
* auditoria ou registro, se aplicável

## 13. Métricas de sucesso

Inclua:

* métrica principal
* métricas secundárias
* baseline atual, se conhecido
* meta esperada
* período de medição
* fonte dos dados

## 14. Dependências

Classifique como:

* bloqueante
* importante
* desejável

## 15. Riscos

Para cada risco, informe:

* risco
* impacto
* probabilidade
* mitigação
* plano de contingência

## 16. Premissas

### Fatos confirmados

### Premissas

### Hipóteses

## 17. Perguntas abertas

| Pergunta | Classificação | Por que importa | Responsável provável |
| -------- | ------------- | --------------- | -------------------- |

Classificação:

* bloqueante
* importante
* desejável

## 18. Definition of Ready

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
