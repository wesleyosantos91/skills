---
name: database-migration
description: >-
  Independente de linguagem, para bancos relacionais; referências para Flyway,
  Liquibase e PostgreSQL. Cria e revisa migrações de esquema e de dados com
  integridade no banco, expand/contract para mudanças incompatíveis, avaliação de
  lock em tabelas grandes, índices justificados, rollback e testes contra o banco
  real. Use ao criar ou alterar tabela, coluna, índice, constraint ou migração de
  dados. Não use para escolher a tecnologia de persistência nem para alterar
  migração já aplicada.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Database Migration

## Objetivo

Mudar o esquema sem perder dados, sem indisponibilidade inesperada e mantendo a integridade garantida pelo próprio banco.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Banco, versão e ferramenta de migração | Descubra pelo build e pela pasta de migrações (`db/migration`, `db/changelog`) |
| Tamanho das tabelas afetadas e janela de deploy | Pergunte; sem resposta, trate tabelas como grandes e marque o custo como "a medir" |
| Como os testes sobem o banco | Descubra; prefira o mesmo banco de produção em contêiner |

## Fluxo de execução

1. **Convenção:** siga nome e versionamento da ferramenta (Flyway: `V<versão>__<descricao>.sql`), uma mudança coesa por migração.
2. **Integridade no banco:** `NOT NULL`, `CHECK`, `UNIQUE` e chaves estrangeiras quando o contrato exigir.
3. **Dados existentes:** coluna `NOT NULL` nova precisa de default ou de preenchimento antes da constraint.
4. **Compatibilidade com a versão em execução:** durante o deploy, a versão anterior da aplicação roda contra o esquema novo. Mudança incompatível segue expand/contract (`references/expand-contract.md`).
5. **Lock e duração:** avalie operações que reescrevem a tabela ou seguram lock exclusivo (`references/postgresql-locks.md`); meça em volume realista ou marque como "a medir".
6. **Índices:** para consultas e ordenações previstas, cada um justificado; em tabela grande, criação concorrente.
7. **Rollback:** descreva como voltar (migração reversa, restauração, ou "irreversível" declarado com plano de mitigação).
8. **Testes** contra o banco real: migração do zero, migração a partir da versão anterior com dados, constraints e concorrência quando o contrato exigir.

## Regras de decisão

- Nunca edite migração já aplicada ou integrada; crie uma nova.
- Renomear coluna ou tabela em uso é mudança incompatível: expand/contract, nunca `RENAME` direto com a aplicação antiga rodando.
- Migração de dados volumosa em lotes, idempotente e retomável, separada da mudança de esquema.
- Traduza violação de constraint para erro de domínio na aplicação, sem expor SQL na resposta.

## Restrições

- Sem `DROP` ou `TRUNCATE` sem autorização explícita.
- Sem credenciais em migrações ou no código.
- Sem banco em memória de outro fornecedor para provar constraint, SQL específico ou transação.

## Contrato de saída

Migrações criadas, impacto em dados existentes, avaliação de lock e duração (medida ou "a medir"), compatibilidade com a versão anterior da aplicação, plano de rollback e testes executados com resultado.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/expand-contract.md` | Renomear, mudar tipo, dividir ou remover coluna ou tabela em uso |
| `references/postgresql-locks.md` | PostgreSQL: operações que bloqueiam, índice concorrente, timeouts |
| `references/flyway-liquibase.md` | Detalhes de Flyway ou Liquibase |
