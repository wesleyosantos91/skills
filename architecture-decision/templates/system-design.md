# System Design — <nome do sistema ou mudança>

Campos sem resposta ficam como "não informado". Não antecipe métricas, datas ou aprovações. Rotule hipóteses.

## Requisitos e invariantes

<Funcionais, não funcionais, usuários, exclusões, resultado de negócio esperado. Invariantes que nunca podem ser violadas.>

## Escala e latência

<TPS médio e de pico, tamanho de payload, volume diário, retenção, percentis exigidos. Mostre as contas (estimativa back-of-the-envelope).>

## Domínio, APIs e eventos

<Bounded contexts; contratos de requisição, resposta e evento; erros; chave de idempotência; versionamento.>

## Dados e consistência

<Modelo, chaves, índices, transações, invariantes, replicação, migração.>

## Arquitetura

<Fluxos síncronos e assíncronos, fronteiras, dependências. Diagrama C4 de contexto e de container.>

## Falhas e resiliência

<Timeout, retry, deduplicação, backpressure, compensação, recuperação. O que acontece quando cada dependência falha.>

## Segurança e privacidade

<Identidade, autorização, threat model resumido, minimização e retenção de dados.>

## Observabilidade

<SLIs e SLOs, error budget, traces, alertas, runbooks.>

## Rollout e rollback

<Canary, compatibilidade, expand/contract, kill switch, efeitos irreversíveis.>

## Custos e trade-offs

<Modelo de custo parametrizado, ao menos duas alternativas, risco residual, condição para revisitar.>

## Decisões a registrar

| Decisão | ADR | Estado |
| --- | --- | --- |
| <decisão> | ADR-NNNN | Proposta |

## Verificação de preenchimento

- [ ] Fatos separados de hipóteses e de planejamento
- [ ] Critérios ligados a artefatos verificáveis
- [ ] Dados sanitizados e limitações explícitas
