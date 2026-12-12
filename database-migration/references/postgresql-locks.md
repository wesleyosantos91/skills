# PostgreSQL: locks e operações longas

Documentação oficial: modos de lock (https://www.postgresql.org/docs/current/explicit-locking.html), `ALTER TABLE` (https://www.postgresql.org/docs/current/sql-altertable.html), `CREATE INDEX` (https://www.postgresql.org/docs/current/sql-createindex.html). Comportamento varia por versão: confirme na documentação da versão em uso.

| Operação | Risco | Alternativa |
| --- | --- | --- |
| `CREATE INDEX` | Bloqueia escritas durante a criação | `CREATE INDEX CONCURRENTLY` (não roda dentro de transação) |
| `ADD COLUMN` com default volátil, ou mudança de tipo que reescreve a tabela | Reescrita com lock exclusivo | Coluna nullable, preenchimento em lotes, depois a constraint |
| `ADD COLUMN ... DEFAULT <constante>` | Barato desde o PostgreSQL 11 (sem reescrita) | — |
| `SET NOT NULL` | Varredura completa com lock exclusivo | `CHECK (col IS NOT NULL) NOT VALID`, `VALIDATE CONSTRAINT`, depois `SET NOT NULL` (PostgreSQL 12+ usa a constraint validada) |
| `ADD FOREIGN KEY` / `ADD CHECK` | Validação com lock | `NOT VALID` e depois `VALIDATE CONSTRAINT` |
| Qualquer `ALTER TABLE` | Espera por transações longas e bloqueia quem chega depois | `SET lock_timeout = '5s'` na migração, com retry |

## Índice concorrente dentro de ferramenta de migração

`CREATE INDEX CONCURRENTLY` falha dentro de bloco de transação, inclusive junto com outros comandos na mesma migração transacional.

- **Flyway:** migração só com o índice, marcada para rodar fora de transação (arquivo de configuração do script, por exemplo `V7__idx_order_customer.sql.conf` com `executeInTransaction=false`; confira o mecanismo suportado pela sua versão).
- **Liquibase:** changeset próprio com `runInTransaction: false`.
- Se a criação falhar, o índice fica `INVALID`: remova (`DROP INDEX CONCURRENTLY`) e recrie.

## Medição

Rode a migração numa cópia com volume realista e registre tempo e locks (`pg_locks`, `pg_stat_activity`). Sem medição, declare "a medir"; não estime números.
