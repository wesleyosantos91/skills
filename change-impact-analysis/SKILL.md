---
name: change-impact-analysis
description: >-
  Independente de stack. Avalia o impacto de uma mudança antes de implementá-la:
  consumidores de APIs e eventos, compatibilidade retroativa, banco e dados
  existentes, transações, dependências entre módulos, operação, regressões e
  rollback, produzindo matriz de impacto, risco e mitigação. Use quando a mudança
  tocar contrato, modelo de dados, mensageria, infraestrutura da aplicação ou fluxo
  crítico, e quando perguntarem, antes de implementar, quem é afetado, quais os
  riscos e o rollback, ou se é seguro remover, renomear ou mudar o tipo de algo
  público (método, campo, coluna, evento, endpoint). Para revisar um diff já
  pronto, use revisão de código. Não use para mudança trivial sem efeito externo (registre a dispensa).
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Change Impact Analysis

## Objetivo

Tornar explícito o que a mudança pode quebrar, para quem, e como desfazer, antes de escrever código. A análise informa a decisão humana; não autoriza a mudança nem altera contratos aprovados.

## Quando é obrigatória

Mudança em contrato HTTP ou de evento (campo, tipo, status, semântica), esquema ou dados existentes, transação ou isolamento, configuração ou dependência de infraestrutura, fluxo crítico, comunicação entre módulos.

**Dispensa** (uma linha de justificativa): refatoração sem mudança de comportamento coberta por testes, documentação, testes novos, correção local sem efeito em contrato.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Descrição da mudança e critérios de aceite | Peça |
| Código, contratos (OpenAPI, schemas) e migrações da área | Leia no repositório |
| Lista de consumidores | Busque no código e na documentação; desconhecido é incógnita, não "nenhum" |

## Fluxo de execução

1. **Superfície:** contratos, tabelas, eventos, configurações e módulos tocados, com arquivos.
2. **Consumidores:** quem chama ou consome cada contrato (código, documentação, times).
3. **Compatibilidade:** para cada contrato, compatível, compatível via expand/contract, ou quebra, pela matriz de `references/compatibility-matrix.md` (HTTP, eventos, Protobuf, partições do Kafka, DDL do PostgreSQL, bibliotecas). Diga se a classificação vem de norma ou de convenção.
4. **Dados:** migração necessária, volume afetado, lock e duração (medidos ou "a medir"), dados existentes que violariam novas restrições, reversibilidade.
5. **Transações e concorrência:** fronteiras alteradas, risco de deadlock, idempotência de consumidores e reprocessamento.
6. **Operação:** configuração nova, feature flags, métricas e alertas afetados, custo.
7. **Regressões:** comportamentos existentes que dependem do que muda; testes que os protegem ou que faltam.
8. **Rollback:** como desfazer (revert, flag, migração reversa, expand/contract) e o que não é reversível.
9. **Risco:** baixo, médio ou alto por probabilidade × impacto; aponte as áreas que pedem revisão aprofundada (segurança, desempenho, observabilidade, arquitetura).

## Regras de decisão

- Mudança irreversível (remoção de dados, quebra de contrato publicado) exige aprovação explícita antes de implementar.
- Consumidor desconhecido de contrato público bloqueia quebra de compatibilidade até ser resolvido ou até haver período de convivência.
- Sem números inventados: meça ou marque como "a medir".

## Contrato de saída

| Item afetado | Tipo | Consumidores | Compatibilidade | Risco | Mitigação | Rollback |
| --- | --- | --- | --- | --- | --- | --- |

Mais: risco geral, incógnitas que bloqueiam, decisões humanas pendentes e testes de regressão necessários.

## Exemplo

> `PATCH /orders/{id}` passa a exigir `version` (lock otimista). Consumidores: app mobile e `billing-service` (não se sabe se envia o campo: incógnita). Compatibilidade: quebra. Mitigação: aceitar ausência por uma versão (expand/contract) e logar chamadas sem `version`. Rollback: revert sem migração. Risco: alto.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/compatibility-matrix.md` | Classificar compatibilidade de HTTP, eventos, Protobuf, Kafka, DDL do PostgreSQL, bibliotecas e configuração |
