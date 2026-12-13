---
name: transactional-outbox-inbox
description: >-
  Independente de linguagem, para serviços com banco relacional; referências com
  SQL de PostgreSQL e exemplos em Java/Spring. Projeta, implementa e revisa
  Transactional Outbox (publicação confiável sem dual-write) e Inbox (consumo
  idempotente), com relay por lease e fencing, retry com backoff e jitter, e
  testes de falha. Use ao publicar eventos a partir de uma transação de banco ou ao
  garantir efeito único no consumidor. Não use para escolher broker.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Transactional Outbox e Inbox

## Objetivo

Tornar a publicação de eventos consistente com o estado do banco e o consumo idempotente, com **at-least-once** declarado e sem prometer exactly-once nem transação distribuída.

## Invariantes

1. O estado de negócio e a intenção de publicação (linha na Outbox) são gravados na **mesma transação**.
2. O `eventId` é gerado uma vez, persistido e reutilizado em todas as tentativas de publicação.
3. A conclusão (`published_at`) só é gravada depois da confirmação do broker.
4. Nenhuma pendência é descartada em silêncio; falha permanente fica visível (log, métrica, alarme).
5. O consumidor reserva o `eventId` na Inbox e aplica o efeito na **mesma transação**; o ACK vem depois do commit.
6. Mesmo `eventId` com conteúdo diferente é erro observável, não duplicata.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Banco e ferramenta de migração do projeto | Descubra pelo build; os exemplos usam PostgreSQL e Flyway |
| Broker e serializador (Kafka/Avro, SQS) | Pergunte; os exemplos usam Kafka |
| Número de réplicas do relay e do consumidor | Assuma mais de uma (o desenho precisa ser seguro com concorrência) |
| Efeitos do consumidor fora do banco (e-mail, API externa) | Registre: a Inbox não os protege; exigem desenho próprio |

## Fluxo de execução

1. **Esquema:** crie Outbox e Inbox pela ferramenta de migração (`references/schema-and-relay.md`).
2. **Escrita:** na transação de negócio, insira a linha na Outbox com `eventId`, `occurredAt`, payload ou referência e, se houver tracing, o `traceparent`.
3. **Relay** em três passos curtos, sem conexão retida durante a rede:
   - reivindicar uma pendência com `FOR UPDATE SKIP LOCKED` e gravar `claim_token` e `claimed_until` (lease);
   - publicar fora de transação, com timeout explícito menor que o lease;
   - confirmar `published_at` **só se o token ainda for o dono** (fencing); em falha, reagendar com backoff e jitter.
4. **Consumidor:** insira na Inbox (`event_id` como chave primária e fingerprint do conteúdo) e aplique o efeito na mesma transação; duplicata idêntica retorna sem efeito.
5. **Observabilidade:** pendentes, idade da mais antiga, tentativas por resultado, duplicatas na Inbox.
6. **Testes** com banco e broker reais: `references/test-plan.md`.
7. **Retenção:** defina com o negócio quando limpar Outbox publicada e Inbox antiga; sem política, registre como pendência.

## Regras de decisão

- Lease maior que o timeout de publicação, com margem para serialização e consulta ao schema registry.
- Backoff: teto `min(máximo, base × 2^(n−1))` com equal jitter (uniforme entre metade do teto e o teto), instante persistido pelo relógio do banco.
- Um processo pausado além do lease pode publicar uma cópia física: aceito, porque a Inbox deduplica.
- Change Data Capture (Debezium) é alternativa ao relay por polling: decisão registrada em ADR.
- Transações do Kafka não tornam banco e Kafka atômicos; não as use como substituto da Outbox.
- **Ordem por agregado:** com várias réplicas e `SKIP LOCKED`, dois eventos do mesmo agregado podem sair fora de ordem. Se o consumidor depende da ordem, reivindique só a pendência mais antiga de cada agregado (o claim ignora agregados com evento anterior pendente) ou faça o consumidor tolerar desordem com versão do agregado. Declare qual das duas.
- **Falha persistente:** defina um limite de tentativas; ao atingi-lo, mantenha a linha, marque-a como falha terminal e alerte. Nunca apague a pendência.
- No produtor Kafka, mantenha `enable.idempotence=true` (padrão desde o Kafka 3.0) e `acks=all`: reduz duplicatas no broker, mas não dispensa a Inbox.

## Restrições

- Não use deduplicação em memória (Set, cache local): não sobrevive a restart nem coordena réplicas.
- Não segure lock de linha nem transação aberta durante a chamada ao broker.
- Não rode relay antigo (sem lease) junto com o novo durante a migração: pare o antigo antes.
- Não remova volumes nem recrie tabelas para "resolver" pendências.

## Contrato de saída

Desenho ou revisão com esquema, fluxo do relay (claim, publish, confirm), estratégia de backoff, comportamento em cada falha (antes do commit, depois do ACK e antes da confirmação, pausa além do lease), garantias e limites declarados, métricas e o plano de testes com resultado. Em revisão, violação de invariante é Critical.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/schema-and-relay.md` | Criar tabelas, SQL do relay e da Inbox (PostgreSQL; exemplos Java/Spring) |
| `references/test-plan.md` | Planejar ou revisar os testes de falha |
