---
name: resilience-patterns
description: >-
  Independente de linguagem; referência específica para Java/Spring (Spring
  Framework 7 e Resilience4j). Escolhe, configura e revisa padrões de resiliência
  em chamadas remotas: timeout, retry com backoff exponencial e jitter, circuit
  breaker, bulkhead e limite de concorrência, fallback e orçamento de retries,
  decidindo o que é retentável e exigindo idempotência. Use ao integrar serviço
  externo, investigar tempestade de retries ou cascata de falhas. Não use para
  mensageria.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Resilience Patterns

## Objetivo

Conter falhas de dependências remotas sem amplificá-las: cada chamada tem limite de tempo, retry só quando é seguro e útil, e a dependência degradada não esgota os recursos do serviço.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Biblioteca de resiliência do projeto | Descubra pelo build; nova biblioteca é decisão registrada em ADR |
| Idempotência da operação remota | Pergunte; sem garantia, a operação **não** é retentável |
| SLO ou orçamento de latência do chamador | Pergunte; sem ele, registre os tempos como hipóteses |
| Contrato de erro da dependência (status, `Retry-After`) | Leia a documentação ou o cliente gerado |

## Fluxo de execução

1. **Mapeie a chamada:** dependência, operação, idempotência, latência típica, orçamento total do chamador.
2. **Timeout** de conexão e de resposta em toda chamada remota, menor que o orçamento do chamador.
3. **Classifique erros** (tabela abaixo) e só então configure retry.
4. **Retry:** poucas tentativas, backoff exponencial com jitter, teto de atraso, e o tempo total (tentativas × timeout + atrasos) dentro do orçamento.
5. **Circuit breaker** quando a dependência pode ficar indisponível por períodos: abre por taxa de falha ou de lentidão, com half-open controlado.
6. **Bulkhead ou limite de concorrência** quando uma dependência lenta pode ocupar todas as threads ou conexões.
7. **Fallback** só com semântica de negócio aceita (valor em cache, resposta degradada); nunca "sucesso" falso.
8. **Observabilidade:** tentativas, esgotamentos, estado do circuito e rejeições por bulkhead.
9. **Testes** com dependência simulada (WireMock, Toxiproxy ou simulador): falha transitória, falha permanente, lentidão e recuperação.

## O que é retentável

| Erro | Retry |
| --- | --- |
| Timeout de conexão, conexão recusada ou resetada | Sim, se a operação for idempotente |
| `503`, `502`, `504` | Sim, se idempotente |
| `429` | Sim, respeitando `Retry-After` |
| `408` | Sim, se idempotente |
| Timeout de leitura em operação **não** idempotente | Não (o efeito pode ter ocorrido); use chave de idempotência (`Idempotency-Key`) aceita pela dependência |
| Outros `4xx` (400, 401, 403, 404, 409, 422) | **Não**: repetir não muda o resultado. Exceção: `409` de `Idempotency-Key` ainda em processamento pode ser repetido depois, com a mesma chave |
| `500` | Só se a dependência documentar como transitório |

## Regras de decisão

- Retry em camadas multiplica tentativas (cliente × gateway × serviço): só uma camada retenta.
- Jitter obrigatório quando muitos clientes podem falhar ao mesmo tempo.
- Orçamento de retries (por exemplo, no máximo 10% das requisições como retries) evita tempestade sob falha ampla.
- Circuito aberto responde rápido com erro claro (por exemplo, 503 para o chamador), sem fila.
- Retry é transparente para o chamador só se o tempo total cabe no timeout dele.

## Restrições

- Não implemente retry manual com laço e `sleep` quando o framework oferece o recurso.
- Não retente operação não idempotente sem chave de idempotência.
- Não use timeout infinito nem padrão da biblioteca sem conferir o valor.

## Contrato de saída

Tabela por dependência: timeout, política de retry (tentativas, atraso base, multiplicador, jitter, teto, erros retentáveis), circuit breaker, bulkhead, fallback, tempo máximo total versus orçamento, métricas e testes. Em revisão: retry de não idempotente e ausência de timeout são High.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/java-spring-resilience.md` | Projeto Java com Spring Framework 7 ou Resilience4j |
