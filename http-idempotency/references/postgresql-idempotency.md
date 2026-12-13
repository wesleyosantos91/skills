# Idempotência HTTP com PostgreSQL

Documentação oficial: `INSERT ... ON CONFLICT` (https://www.postgresql.org/docs/current/sql-insert.html); Problem Details, RFC 9457 (https://www.rfc-editor.org/rfc/rfc9457); Idempotency-Key, draft -09 (https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/).

## Tabela

```sql
CREATE TABLE idempotency_record (
    id              UUID PRIMARY KEY,
    client_id       VARCHAR(100) NOT NULL,
    operation       VARCHAR(100) NOT NULL,             -- ex.: 'POST:/v1/payments'
    key_hash        CHAR(64) NOT NULL,                 -- SHA-256 da Idempotency-Key
    request_hash    CHAR(64) NOT NULL,                 -- SHA-256 do payload canônico
    status          VARCHAR(20) NOT NULL DEFAULT 'PROCESSING',
    resource_id     UUID,
    http_status     SMALLINT,
    response_body   JSONB,
    created_at      TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    expires_at      TIMESTAMPTZ NOT NULL,
    CONSTRAINT uk_idempotency UNIQUE (client_id, operation, key_hash),
    CONSTRAINT ck_idempotency_status CHECK (status IN ('PROCESSING', 'COMPLETED', 'FAILED')),
    CONSTRAINT ck_idempotency_completed CHECK (
        status <> 'COMPLETED' OR (http_status IS NOT NULL AND response_body IS NOT NULL))
);
CREATE INDEX idx_idempotency_expires_at ON idempotency_record (expires_at);
```

## Reserva

```sql
INSERT INTO idempotency_record (id, client_id, operation, key_hash, request_hash, expires_at)
VALUES (:id, :clientId, :operation, :keyHash, :requestHash, CURRENT_TIMESTAMP + :ttl)
ON CONFLICT (client_id, operation, key_hash) DO NOTHING;
```

- 1 linha: dono da chave; processe.
- 0 linhas: `SELECT` do registro existente (READ COMMITTED) e decida: hash diferente → 422; `COMPLETED` → replay; `PROCESSING` → espera limitada (poll com intervalo curto) e depois 409; `FAILED` → regra do projeto (reprocessar ou repetir o erro).

Reserva, efeito e conclusão na **mesma transação** é o desenho mais simples: a segunda requisição concorrente fica bloqueada no índice único até o commit da primeira e então lê `COMPLETED`; se a primeira fizer rollback, a segunda insere e vira dona. Mantenha essa transação curta e com timeout.

Dentro de uma transação maior, a violação de unicidade aborta a transação no PostgreSQL. Use `ON CONFLICT DO NOTHING` ou um `SAVEPOINT` antes do insert.

## Conclusão

Na mesma transação do efeito de negócio:

```sql
UPDATE idempotency_record
SET status = 'COMPLETED', resource_id = :resourceId, http_status = :status,
    response_body = :body, updated_at = CURRENT_TIMESTAMP
WHERE id = :id AND status = 'PROCESSING';
```

Se o efeito precisa de confirmação externa (por exemplo, publicação no broker antes de responder 202), grave a intenção durável (Outbox) e responda 504 em caso de timeout; o retry com a mesma chave reencontra a mesma intenção.

## Testes

| # | Cenário | Esperado |
| --- | --- | --- |
| 1 | Mesma chave e mesmo payload, duas vezes | Mesma resposta, um recurso |
| 2 | Mesma chave e payload diferente | 422, nenhum recurso novo |
| 3 | N requisições concorrentes com a mesma chave em duas réplicas | Um recurso; as demais recebem replay ou resposta de "em processamento" |
| 4 | Restart das instâncias entre as tentativas | Replay com os mesmos IDs (decisão vem do banco) |
| 5 | Falha transitória durante o processamento | Chave não fica presa; retry posterior conclui |
| 6 | Chave ausente ou inválida | 400 sem persistência |
| 7 | Mesma chave em operações diferentes | Tratadas como independentes |
| 8 | Registro expirado | Comportamento documentado (nova criação permitida) |
| 9 | Instância cai depois de reservar e antes de concluir | A chave não fica presa: rollback (mesma transação) ou retomada após o lease |

Use banco real (Testcontainers) nos cenários 3 a 5.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Status e semântica do header | Draft do IETF (ainda não é RFC): https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/ |
| Sintaxe do valor (Structured Field String) | RFC 9651: https://www.rfc-editor.org/rfc/rfc9651 |
| Métodos idempotentes por definição | RFC 9110, seção 9.2.2: https://www.rfc-editor.org/rfc/rfc9110 |
| `ON CONFLICT`, isolamento e locks de índice único | https://www.postgresql.org/docs/current/sql-insert.html e https://www.postgresql.org/docs/current/transaction-iso.html |
| Corpo de erro | RFC 9457: https://www.rfc-editor.org/rfc/rfc9457 |
