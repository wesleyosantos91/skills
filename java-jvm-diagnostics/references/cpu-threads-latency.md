# CPU, threads, concorrência e latência

| Sintoma | Evidência discriminante | Ferramenta |
| --- | --- | --- |
| CPU alta com GC normal | Threads de aplicação no topo do perfil de CPU | async-profiler `-e cpu` ou JFR `jfr view hot-methods`; vários `Thread.print` comparados |
| CPU alta por GC | Tempo e CPU de GC altos, alocação alta | Log de GC, `jfr view gc-cpu-time` (25), `allocation-by-site` |
| CPU "baixa" mas latência alta | Throttling do cgroup | `cpu.stat` (`nr_throttled`), `jfr view container-cpu-throttling` |
| Deadlock | `Thread.print` relata "Found one Java-level deadlock" | `jcmd <pid> Thread.print` |
| Livelock ou starvation | Threads `RUNNABLE` sem progresso, ou sempre esperando o mesmo recurso | Vários thread dumps no tempo; `contention-by-site` |
| Contenção de lock | Threads `BLOCKED` no mesmo monitor | async-profiler `-e lock`; `jfr view contention-by-class` |
| Pool de threads esgotado | Todas as threads do pool ocupadas, fila crescendo | Métricas do executor; thread dump |
| Pool de conexões esgotado | Tempo de aquisição alto, pendentes > 0 | Métricas do pool (HikariCP com Micrometer: `hikaricp.connections.pending`, `hikaricp.connections.acquire`, `hikaricp.connections.timeout`) |
| Pinning de virtual threads | Evento `jdk.VirtualThreadPinned` | `jfr view pinned-threads` (25); no 24+, `synchronized` não causa pinning (JEP 491), mas código nativo e alguns casos da VM ainda causam |
| Event loop bloqueado (Netty, Vert.x, WebFlux) | Avisos de thread bloqueada do framework; thread do loop em I/O bloqueante | Thread dump das threads do loop |
| Safepoints longos | Tempo até o safepoint alto | `-Xlog:safepoint`, `jfr view safepoints` |
| Regressão de startup | Comparação de tempo por fase entre versões | JFR desde a inicialização (`-XX:StartFlightRecording`), `-Xlog:class+load` e o relatório de startup do framework |
| Crash da JVM | Arquivo `hs_err_pid<pid>.log` | Leia a seção do frame problemático (Java, VM ou nativo) e a thread atual |

Antes de culpar a JVM, verifique dependências: latência de banco, DNS, handshakes TLS, rede, lag de Kafka, backlog de SQS, throttling de DynamoDB e serviços externos.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Problemas de desempenho com JFR | https://docs.oracle.com/en/java/javase/25/troubleshoot/troubleshoot-performance-issues-using-jfr.html |
| Log de erro fatal (`hs_err`) | https://docs.oracle.com/en/java/javase/25/troubleshoot/fatal-error-log.html |
| Virtual threads e pinning | https://openjdk.org/jeps/491 e https://docs.oracle.com/en/java/javase/25/core/virtual-threads.html |
| Throttling em cgroup v2 | https://docs.kernel.org/admin-guide/cgroup-v2.html |
