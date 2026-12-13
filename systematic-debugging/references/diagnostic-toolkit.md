# Ferramentas de diagnóstico por sintoma

Comandos de leitura; em ambiente compartilhado ou de produção, só com autorização.

| Sintoma | Ferramenta | Detalhe que importa |
| --- | --- | --- |
| "Funcionava antes" | `git bisect run <script>` | O script sai com 0 (bom), 1 a 127 exceto 125 (ruim) ou 125 (não testável, pular); qualquer outro código aborta o bisect. Termine com `git bisect reset` |
| Teste intermitente | Repetição controlada (`@RepeatedTest`, `pytest --count` com plugin, laço no shell); no Surefire, `rerunFailingTestsCount` só **classifica** como flake, não corrige | Fixe a semente aleatória, o relógio e a ordem para reproduzir |
| Aplicação Java travada ou lenta | `jcmd <pid> Thread.print` (várias amostras com intervalo), JFR | Threads `BLOCKED` no mesmo monitor apontam contenção; a mesma pilha em várias amostras aponta o gargalo |
| Consulta presa no PostgreSQL | `SELECT pid, state, wait_event_type, query FROM pg_stat_activity` e `pg_blocking_pids(pid)` | Mostra quem bloqueia quem; não mate sessão sem autorização |
| Erro só em um ambiente | Diferença de versão de runtime, variáveis, perfil ativo, imagem e dados | Compare valores efetivos (não os arquivos), sem expor segredos |
| Exceção sem contexto | Trace distribuído pelo `trace_id` do log | Sem correlação, a primeira ação é instrumentar, não adivinhar |

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| `git bisect` | https://git-scm.com/docs/git-bisect |
| `jcmd` e diagnóstico da JVM | https://docs.oracle.com/en/java/javase/25/docs/specs/man/jcmd.html |
| Funções de diagnóstico do PostgreSQL | https://www.postgresql.org/docs/current/functions-info.html e https://www.postgresql.org/docs/current/monitoring-stats.html |
| Rerun de testes no Surefire | https://maven.apache.org/surefire/maven-surefire-plugin/test-mojo.html |
