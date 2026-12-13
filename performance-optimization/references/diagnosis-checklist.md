# Checklist de diagnóstico

| Área | O que avaliar | Ferramentas |
| --- | --- | --- |
| Banco | Round-trips por requisição, N+1, índices ausentes, planos, tamanho do resultado, lotes, locks e isolamento | `EXPLAIN (ANALYZE, BUFFERS)` no PostgreSQL, `pg_stat_statements`, log de consultas lentas |
| Pools | Conexões do banco, threads HTTP, executores: tamanho, fila e tempo de espera | Métricas do pool (HikariCP expõe pendentes e tempo de aquisição) |
| Concorrência | Contenção de locks, seções sincronizadas em I/O, fila de tarefas | Profiler, thread dumps |
| I/O e integração | Timeouts, retries, payload, conexões persistentes, chamadas em série que poderiam ser paralelas | Traces distribuídos |
| Memória | Alocação por requisição, retenção, tamanho de cache | Heap dump, profiler de alocação |
| Escala | Ponto de saturação sob concorrência crescente; qual recurso esgota primeiro | Teste de stress em degraus |

## JVM

- **Profiling:** Java Flight Recorder (`jcmd <pid> JFR.start duration=60s filename=rec.jfr`) e JDK Mission Control; async-profiler para CPU e alocação. Documentação: https://docs.oracle.com/en/java/javase/ (guia do JFR da versão em uso)
- **GC:** `-Xlog:gc*` para pausas e frequência; confira o coletor e o heap efetivos (`jcmd <pid> VM.flags`).
- **Contêiner:** a JVM respeita limites de CPU e memória do cgroup; defina o heap por porcentagem (`-XX:MaxRAMPercentage`) e confira o efetivo.
- **Virtual Threads (Java 21+):** ajudam em I/O bloqueante com muita concorrência; não aumentam o limite de conexões do banco nem a CPU disponível. Verifique pinning com o evento JFR `jdk.VirtualThreadPinned` (a propriedade `-Djdk.tracePinnedThreads` foi removida no Java 24, quando `synchronized` deixou de fixar a thread pela JEP 491; ainda fixam frames nativos e alguns casos da VM) e o uso de `ThreadLocal`.
- **Inicialização:** CDS e AOT cache (JEP 483 no Java 24; criação em um passo com `-XX:AOTCacheOutput` e perfil de métodos nas JEPs 514 e 515, Java 25) reduzem o tempo de subida e de aquecimento; meça antes de adotar.

## Leis úteis para raciocinar sobre capacidade

| Lei | Fórmula | Uso |
| --- | --- | --- |
| Lei de Little | `L = λ × W` (itens em sistema = taxa de chegada × tempo no sistema) | 200 req/s com 50 ms de banco → cerca de 10 conexões ocupadas em média; pool menor que isso enfileira |
| Utilização | `U = λ × S` (taxa × tempo de serviço por recurso) | Perto de 100%, a fila e a latência crescem de forma não linear; meça a saturação, não só a média |
| Amdahl | Ganho máximo limitado pela parte serial | Paralelizar não ajuda se o gargalo é um recurso único (lock, banco) |

Use essas leis para formular hipóteses e dimensionar, e confirme sempre com medição. Pool de conexões maior que o banco suporta piora a latência; o ponto ótimo se mede.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| JFR, `jcmd`, eventos | Guia do JDK Flight Recorder da versão em uso: https://docs.oracle.com/en/java/javase/ |
| Coletores de GC e ajuste | HotSpot GC Tuning Guide da versão em uso: https://docs.oracle.com/en/java/javase/ |
| Planos e estatísticas do PostgreSQL | https://www.postgresql.org/docs/current/using-explain.html e https://www.postgresql.org/docs/current/pgstatstatements.html |
| Pool HikariCP (métricas, dimensionamento) | https://github.com/brettwooldridge/HikariCP/wiki/About-Pool-Sizing |
| async-profiler | https://github.com/async-profiler/async-profiler |
