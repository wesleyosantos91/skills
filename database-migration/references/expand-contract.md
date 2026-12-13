# Expand/contract

Mudança incompatível feita em etapas, cada uma compatível com a versão da aplicação que roda ao lado dela.

## Exemplo: renomear `customer.name` para `customer.full_name`

| Etapa | Banco | Aplicação |
| --- | --- | --- |
| 1. Expand | Adiciona `full_name` (nullable) | Versão N+1 grava nas duas colunas, lê de `name` |
| 2. Migrar | Preenche `full_name` a partir de `name` em lotes | — |
| 3. Trocar leitura | `full_name` `NOT NULL` (depois do preenchimento) | Versão N+2 lê de `full_name`, ainda grava nas duas |
| 4. Parar escrita antiga | — | Versão N+3 grava só em `full_name` |
| 5. Contract | Remove `name` | — |

Cada etapa vai em deploy próprio, e a seguinte só começa com a anterior estável em todos os ambientes.

## Outras mudanças

- **Mudar tipo:** coluna nova com o tipo novo, mesmo fluxo.
- **Dividir tabela:** tabela nova, escrita dupla, migração, troca de leitura, remoção.
- **Remover coluna:** primeiro a aplicação deixa de usá-la (e o ORM deixa de mapeá-la); depois a migração remove.
- **Constraint nova em tabela com dados:** crie como não validada e valide depois (PostgreSQL: `ADD CONSTRAINT ... NOT VALID` seguido de `VALIDATE CONSTRAINT`).

## Migração de dados em lotes

```sql
UPDATE customer SET full_name = name
WHERE id IN (
    SELECT id FROM customer WHERE full_name IS NULL ORDER BY id LIMIT 5000
);
```

Repita até zero linhas; idempotente (o filtro `full_name IS NULL` permite retomar) e com transações curtas.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Operações que reescrevem ou bloqueiam | `postgresql-locks.md` desta Skill e https://www.postgresql.org/docs/current/sql-altertable.html |
| Constraints `NOT VALID` | https://www.postgresql.org/docs/current/sql-altertable.html |
