---
name: messaging-integration
description: >-
  Independente de stack, com referências para Kafka com Spring (Java) e AWS
  SQS/SNS/EventBridge. Projeta e revisa integrações assíncronas: escolha do broker,
  desenho de eventos, publicação confiável, consumidor idempotente, retry, DLQ,
  ordenação, evolução de schema e observabilidade. Use ao criar ou alterar
  produtor ou consumidor de mensagens, tópicos, filas ou fan-out. Não use para
  APIs síncronas nem para escrever teste de contrato de mensagem.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Messaging Integration

## Objetivo

Garantir que mensagens não sejam perdidas nem produzam efeito duplicado, que falhas sejam isoladas e que o fluxo seja observável. Entrega **at-least-once** é a premissa: todo consumidor é idempotente.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Broker e bibliotecas já usados no projeto | Descubra pelo build e pela configuração; broker novo é decisão arquitetural, registrada em ADR |
| Requisitos de ordenação, volume, latência e retenção | Pergunte; sem resposta, registre como hipótese |
| Contratos de evento existentes (Avro, JSON Schema, Protobuf) | Proponha formato e versionamento |

## Fluxo de execução

1. **Broker:** use o do projeto. Para escolha nova, compare com a tabela de `references/broker-selection.md` e registre ADR.
2. **Evento:** fato imutável no passado (`order.created`), com `eventId` único, `eventType`, versão do schema, `occurredAt`, `correlationId` e payload sem dados sensíveis desnecessários.
3. **Publicação confiável:** nunca grave no banco e publique no broker como duas operações independentes (dual-write). Use Outbox transacional (intenção gravada na mesma transação do estado e publicada por um relay) ou Change Data Capture.
4. **Consumidor idempotente:** registre o `eventId` processado **na mesma transação do efeito**, ou use controle de estado com expiração quando o efeito não for transacional. Padrões corretos e incorretos: `references/idempotent-consumer.md`.
5. **Confirmação:** confirme (ACK, commit de offset, delete da mensagem) só depois que o efeito foi persistido.
6. **Falhas:** distinga erro transitório (retry com backoff e jitter) de mensagem inválida (direto para DLQ/DLT, sem retry). Toda DLQ tem alarme, retenção e procedimento de reprocessamento.
7. **Ordenação:** só onde o domínio exige; use chave de partição (Kafka) ou message group (SQS FIFO) pela entidade.
8. **Schema:** mudanças aditivas e compatíveis; breaking change exige novo tipo ou versão e período de convivência; com schema registry, verifique a compatibilidade antes de registrar.
9. **Observabilidade:** contadores de recebidas, processadas por resultado, duplicadas e enviadas à DLQ; lag ou idade da mensagem mais antiga; propagação de trace pelo header.
10. **Teste:** cenários de duplicata, falha após o efeito e antes do ACK, mensagem inválida e broker indisponível, com broker real (Testcontainers ou emulador local).

## Regras de decisão

- Mensagem inválida (desserialização, schema) nunca bloqueia a fila nem entra em retry infinito: vai para DLQ com o motivo.
- Retry só para operação idempotente; limite de tentativas definido.
- Consumidor lento: ajuste concorrência e lote antes de aumentar recursos; meça o lag.
- Não prometa exactly-once de ponta a ponta; documente o que é at-least-once e onde está a deduplicação.

## Restrições

- Não altere contratos de evento publicados sem versionamento e aviso aos consumidores.
- Não descarte mensagens silenciosamente (`continue` sem registro nem DLQ).

## Contrato de saída

Desenho ou revisão com: broker e justificativa, contrato do evento, estratégia de publicação, estratégia de idempotência, política de retry e DLQ, ordenação, evolução de schema, métricas e alarmes, e os testes de falha. Em revisão, achados com severidade (Critical para perda de mensagem ou efeito duplicado).

## Checklist

- [ ] Sem dual-write entre banco e broker
- [ ] Consumidor idempotente com registro na mesma transação do efeito
- [ ] ACK só após o efeito persistido
- [ ] DLQ com alarme, retenção e reprocessamento
- [ ] Retry com backoff e jitter, limitado
- [ ] Ordenação por chave onde o domínio exige
- [ ] Schema versionado e compatível
- [ ] `correlationId` e trace propagados
- [ ] Métricas de lag, falhas e DLQ
- [ ] Testes de duplicata, falha e mensagem inválida

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/idempotent-consumer.md` | Implementar ou revisar consumidor |
| `references/broker-selection.md` | Escolher broker ou topologia (fan-out, ponto a ponto) |
| `references/java-spring-kafka.md` | Projeto Java com Spring for Apache Kafka |
| `references/aws-sqs-sns.md` | SQS, SNS, EventBridge ou Lambda com fila |
