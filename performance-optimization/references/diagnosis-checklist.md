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

- **Profiling:** Java Flight Recorder (`jcmd <pid> JFR.start duration=60s filename=rec.jfr`) e JDK Mission Control; async-profiler para CPU e alocação. Documentação: https://docs.oracle.com/en/java/javase/21/jfapi/
- **GC:** `-Xlog:gc*` para pausas e frequência; confira o coletor e o heap efetivos (`jcmd <pid> VM.flags`).
- **Contêiner:** a JVM respeita limites de CPU e memória do cgroup; defina o heap por porcentagem (`-XX:MaxRAMPercentage`) e confira o efetivo.
- **Virtual Threads (Java 21+):** ajudam em I/O bloqueante com muita concorrência; não aumentam o limite de conexões do banco nem a CPU disponível. Verifique pinning (`-Djdk.tracePinnedThreads` até o Java 23; a partir do Java 24 `synchronized` não fixa mais a thread) e uso de `ThreadLocal`.
- **Inicialização:** CDS e AOT cache (JEP 483, Java 24+) reduzem o tempo de subida; meça antes de adotar.
