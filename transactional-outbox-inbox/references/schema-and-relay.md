# Esquema e relay (PostgreSQL)

Documentação oficial: `SELECT ... FOR UPDATE SKIP LOCKED` (https://www.postgresql.org/docs/current/sql-select.html), `UPDATE ... RETURNING` (https://www.postgresql.org/docs/current/sql-update.html), transações programáticas do Spring (https://docs.spring.io/spring-framework/reference/data-access/transaction/programmatic.html).

## Outbox

```sql
CREATE TABLE order_outbox (
    event_id        UUID PRIMARY KEY,
    aggregate_id    UUID NOT NULL,
    event_type      VARCHAR(100) NOT NULL,
    payload         JSONB NOT NULL,                 -- ou referência ao agregado
    occurred_at     TIMESTAMPTZ NOT NULL,
    published_at    TIMESTAMPTZ,
    attempts        INTEGER NOT NULL DEFAULT 0,
    next_attempt_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    last_failure    VARCHAR(128),                   -- tipo do erro, sem dados sensíveis
    claim_token     UUID,
    claimed_until   TIMESTAMPTZ,
    traceparent     VARCHAR(55),
    tracestate      VARCHAR(512),
    CONSTRAINT order_outbox_claim_pair CHECK (
        (claim_token IS NULL AND claimed_until IS NULL)
        OR (claim_token IS NOT NULL AND claimed_until IS NOT NULL)),
    CONSTRAINT order_outbox_published_unclaimed CHECK (published_at IS NULL OR claim_token IS NULL)
);
CREATE INDEX order_outbox_pending ON order_outbox (next_attempt_at) WHERE published_at IS NULL;
```

## Relay: três transações curtas

**1. Claim** (READ COMMITTED; `attempts` conta reivindicações iniciadas):

```sql
WITH c AS (
    SELECT event_id FROM order_outbox
    WHERE published_at IS NULL
      AND next_attempt_at <= CURRENT_TIMESTAMP
      AND (claimed_until IS NULL OR claimed_until <= CURRENT_TIMESTAMP)
    ORDER BY next_attempt_at
    LIMIT 1
    FOR UPDATE SKIP LOCKED)
UPDATE order_outbox o
SET claim_token = :token,
    claimed_until = CURRENT_TIMESTAMP + (:leaseMs * INTERVAL '1 millisecond'),
    attempts = o.attempts + 1
FROM c WHERE o.event_id = c.event_id
RETURNING o.*;
```

Commit e liberação da conexão. **2. Publicar** fora de transação, aguardando o ACK com timeout menor que o lease, com a chave de partição pela entidade.

**3a. Confirmar** (fencing pelo token):

```sql
UPDATE order_outbox
SET published_at = CURRENT_TIMESTAMP, last_failure = NULL, claim_token = NULL, claimed_until = NULL
WHERE event_id = :eventId AND claim_token = :token AND published_at IS NULL
  AND claimed_until > CURRENT_TIMESTAMP;
```

**3b. Reagendar** em falha:

```sql
UPDATE order_outbox
SET next_attempt_at = CURRENT_TIMESTAMP + (:delayMs * INTERVAL '1 millisecond'),
    last_failure = :failureType, claim_token = NULL, claimed_until = NULL
WHERE event_id = :eventId AND claim_token = :token AND published_at IS NULL
  AND claimed_until > CURRENT_TIMESTAMP;
```

Para preservar a ordem por agregado com várias réplicas, acrescente ao `WHERE` do claim: `AND NOT EXISTS (SELECT 1 FROM order_outbox p WHERE p.aggregate_id = order_outbox.aggregate_id AND p.published_at IS NULL AND p.occurred_at < order_outbox.occurred_at)`, com índice em `(aggregate_id, occurred_at) WHERE published_at IS NULL`. Um evento com falha terminal bloqueia os seguintes do mesmo agregado; isso precisa de alerta.

Zero linhas atualizadas significa que outro dono assumiu: registre e não repita a operação. Em PostgreSQL, `CURRENT_TIMESTAMP` é o início da transação; como as transações são curtas, isso é aceitável.

## Backoff com equal jitter

```text
teto(n)  = min(maximo, base × 2^(n−1))
atraso   = uniforme(teto/2, teto)
```

Com base 1 s e máximo 60 s: 0,5–1 s, 1–2 s, 2–4 s … 30–60 s.

## Inbox

```sql
CREATE TABLE order_inbox (
    event_id     UUID PRIMARY KEY,
    fingerprint  CHAR(64) NOT NULL,                 -- SHA-256 do conteúdo relevante
    processed_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);
```

```sql
INSERT INTO order_inbox (event_id, fingerprint) VALUES (:eventId, :fingerprint)
ON CONFLICT (event_id) DO NOTHING;
```

Zero linhas inseridas: leia o fingerprint gravado; igual → duplicata (retorne sem efeito); diferente → erro observável.

## Java/Spring

- Relay com `TransactionTemplate` em `PROPAGATION_REQUIRES_NEW` e timeout curto para claim e confirmação; publicação fora dele.
- Agendamento pela infraestrutura do Spring (`@Scheduled` ou `TaskScheduler`), sem executor manual.
- Consumidor: método `@Transactional` que faz a reserva na Inbox e o efeito; `Acknowledgment.acknowledge()` chamado depois que o proxy transacional retorna.
- Virtual Threads não corrigem atomicidade nem o limite de partições; não as adote sem medição.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| `FOR UPDATE SKIP LOCKED`, níveis de lock | https://www.postgresql.org/docs/current/sql-select.html#SQL-FOR-UPDATE-SHARE e https://www.postgresql.org/docs/current/explicit-locking.html |
| Garantias do produtor Kafka (`acks`, idempotência, retries) | https://kafka.apache.org/documentation/#producerconfigs |
| Outbox por CDC | Debezium Outbox Event Router: https://debezium.io/documentation/reference/stable/transformations/outbox-event-router.html |
| Propagação de contexto (`traceparent`) | W3C Trace Context: https://www.w3.org/TR/trace-context/ |
| Transações e listeners no Spring | https://docs.spring.io/spring-framework/reference/data-access/transaction.html e https://docs.spring.io/spring-kafka/reference/ |
