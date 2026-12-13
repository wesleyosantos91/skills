# Flyway e Liquibase

Documentação oficial: Flyway (https://documentation.red-gate.com/flyway), Liquibase (https://docs.liquibase.com/).

## Flyway

- Versionadas: `V<versão>__<descricao>.sql`, aplicadas uma vez, em ordem; checksum detecta edição posterior.
- Repetíveis: `R__<descricao>.sql`, reaplicadas quando o conteúdo muda (views, funções).
- `validate` na inicialização ou na CI falha se uma migração aplicada foi alterada: não "conserte" com `repair` sem entender a causa.
- `outOfOrder` desligado por padrão; ligar só com motivo (branches paralelas) e consciente do risco.
- Migração Java (`BaseJavaMigration`) para lógica que SQL não expressa bem; evite usar classes de domínio da aplicação dentro dela (elas mudam com o tempo).

## Liquibase

- Changelog mestre incluindo arquivos por mudança; cada changeset com `id` e `author` estáveis.
- `rollback` explícito em changesets de SQL bruto.
- `preConditions` para migrações que dependem do estado (por exemplo, coluna já existe).
- `runInTransaction: false` para operações que não aceitam transação.

## Spring Boot

- Spring Boot 4: a autoconfiguração de cada ferramenta vem do starter próprio (`spring-boot-starter-flyway`, `spring-boot-starter-liquibase`); só `flyway-core` no classpath não basta mais. Com PostgreSQL, o Flyway também precisa de `flyway-database-postgresql`.
- Flyway e Liquibase rodam na inicialização quando estão no classpath; em ambientes com várias réplicas, só uma aplica (lock da ferramenta), as demais esperam.
- Migração longa na inicialização atrasa o health check: considere rodar a migração como etapa separada do deploy.

## Testes

- Testcontainers com a mesma imagem e versão de produção.
- Teste de migração a partir da última versão de produção com dados representativos, não só do banco vazio.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Comandos, configuração e script config files do Flyway | https://documentation.red-gate.com/flyway |
| Changesets, preconditions e rollback do Liquibase | https://docs.liquibase.com/ |
| Integração com Spring Boot (propriedades `spring.flyway.*`, `spring.liquibase.*`) | https://docs.spring.io/spring-boot/how-to/data-initialization.html |
| Banco real em teste | https://java.testcontainers.org/ |
