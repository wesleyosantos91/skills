# PostgreSQL: locks e operações longas

Documentação oficial: modos de lock (https://www.postgresql.org/docs/current/explicit-locking.html), `ALTER TABLE` (https://www.postgresql.org/docs/current/sql-altertable.html), `CREATE INDEX` (https://www.postgresql.org/docs/current/sql-createindex.html). Comportamento varia por versão: confirme na documentação da versão em uso.

| Operação | Risco | Alternativa |
| --- | --- | --- |
| `CREATE INDEX` | Bloqueia escritas durante a criação | `CREATE INDEX CONCURRENTLY` (não roda dentro de transação) |
| `ADD COLUMN` com default volátil, ou mudança de tipo que reescreve a tabela | Reescrita com lock exclusivo | Coluna nullable, preenchimento em lotes, depois a constraint |
| `ADD COLUMN ... DEFAULT <constante>` | Barato desde o PostgreSQL 11 (sem reescrita) | — |
| `SET NOT NULL` | Varredura completa com lock exclusivo | PostgreSQL 18+: `ADD CONSTRAINT <nome> NOT NULL col NOT VALID` e depois `VALIDATE CONSTRAINT`. Versões 12 a 17: `CHECK (col IS NOT NULL) NOT VALID`, `VALIDATE CONSTRAINT`, depois `SET NOT NULL` (usa a constraint validada) |
| `ADD FOREIGN KEY` / `ADD CHECK` | Validação com lock | `NOT VALID` e depois `VALIDATE CONSTRAINT` |
| Qualquer `ALTER TABLE` | Espera por transações longas e bloqueia quem chega depois | `SET lock_timeout = '5s'` na migração, com retry |

## Índice concorrente dentro de ferramenta de migração

`CREATE INDEX CONCURRENTLY` falha dentro de bloco de transação, inclusive junto com outros comandos na mesma migração transacional.

- **Flyway:** migração só com o índice, marcada para rodar fora de transação (arquivo de configuração do script, por exemplo `V7__idx_order_customer.sql.conf` com `executeInTransaction=false`; confira o mecanismo suportado pela sua versão).
- **Flyway e o lock de controle:** por padrão o Flyway segura um lock transacional no PostgreSQL, e o `CREATE INDEX CONCURRENTLY` pode travar esperando por ele; configure `flyway.postgresql.transactional.lock=false` (https://documentation.red-gate.com/fd/flyway-postgresql-transactional-lock-setting-277579114.html).
- **Liquibase:** changeset próprio com `runInTransaction: false`.
- Se a criação falhar, o índice fica `INVALID`: remova (`DROP INDEX CONCURRENTLY`) e recrie.

## Medição

Rode a migração numa cópia com volume realista e registre tempo e locks (`pg_locks`, `pg_stat_activity`). Sem medição, declare "a medir"; não estime números.

## Lock por comando (PostgreSQL)

Fonte: tabela de modos de lock e a seção de cada subcomando em `ALTER TABLE`. Confira na versão em uso.

| Comando | Lock na tabela | Bloqueia leitura? | Bloqueia escrita? | Observação |
| --- | --- | --- | --- | --- |
| `CREATE INDEX` | `SHARE` | Não | **Sim**, durante toda a criação | Use `CONCURRENTLY` em tabela com escrita |
| `CREATE INDEX CONCURRENTLY` | `SHARE UPDATE EXCLUSIVE` | Não | Não | Duas varreduras; mais lento; fora de transação |
| `REINDEX CONCURRENTLY` (PG12+) | `SHARE UPDATE EXCLUSIVE` | Não | Não | Reconstrói índice inchado ou `INVALID` |
| `ALTER TABLE ... ADD COLUMN` (sem reescrita) | `ACCESS EXCLUSIVE`, curto | **Sim**, enquanto espera e executa | **Sim** | Rápido, mas espera transações longas: use `lock_timeout` |
| `ALTER TABLE ... DROP COLUMN` | `ACCESS EXCLUSIVE`, curto | Sim | Sim | Só marca a coluna; espaço volta com reescrita futura |
| `ALTER COLUMN TYPE` com reescrita | `ACCESS EXCLUSIVE`, longo | Sim | Sim | Expand/contract; algumas mudanças (aumentar `varchar(n)`) não reescrevem |
| `ADD CONSTRAINT ... NOT VALID` | `ACCESS EXCLUSIVE` (CHECK) ou `SHARE ROW EXCLUSIVE` (FK), curto | Depende | Sim, curto | Não valida linhas existentes |
| `VALIDATE CONSTRAINT` | `SHARE UPDATE EXCLUSIVE` | Não | Não | Varre a tabela sem bloquear escrita |
| `ADD PRIMARY KEY USING INDEX` / `ADD UNIQUE USING INDEX` | `ACCESS EXCLUSIVE`, curto | Sim, curto | Sim, curto | Crie antes o índice único com `CONCURRENTLY` |
| `ALTER TABLE ... DETACH PARTITION ... CONCURRENTLY` (PG14+) | `SHARE UPDATE EXCLUSIVE` | Não | Não | Fora de transação |
| `VACUUM FULL`, `CLUSTER` | `ACCESS EXCLUSIVE`, longo | Sim | Sim | Evite em produção; avalie `pg_repack` (extensão externa) com aprovação |

Armadilha comum: um `ACCESS EXCLUSIVE` curto que espera uma transação longa bloqueia **todas** as consultas que chegam depois dele. Por isso `SET lock_timeout` (por exemplo, `'5s'`) com retry da migração.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Qual lock cada subcomando toma | https://www.postgresql.org/docs/current/sql-altertable.html (seção de cada forma) e https://www.postgresql.org/docs/current/explicit-locking.html |
| Índices concorrentes e falhas | https://www.postgresql.org/docs/current/sql-createindex.html#SQL-CREATEINDEX-CONCURRENTLY |
| `lock_timeout`, `statement_timeout` | https://www.postgresql.org/docs/current/runtime-config-client.html |
| Novidades e mudanças por versão | Release notes: https://www.postgresql.org/docs/release/ |
