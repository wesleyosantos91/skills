# Primitivas, executors e ciclo de vida

## Qual primitiva

| Necessidade | Primitiva |
| --- | --- |
| Exclusão mútua simples | `synchronized` |
| Exclusão com timeout, `tryLock`, interrupção ou várias condições | `ReentrantLock` |
| Muitas leituras, poucas escritas | `ReentrantReadWriteLock`; `StampedLock` só com leitura otimista medida (não é reentrante) |
| Limitar acessos simultâneos a um recurso | `Semaphore` |
| Esperar N eventos uma vez | `CountDownLatch` |
| Fases repetidas com participantes variáveis | `Phaser` |
| Contador ou referência atômica | `AtomicLong`, `AtomicReference`, `LongAdder` |
| Produtor-consumidor | `BlockingQueue` com capacidade limitada |

## Pools de threads de plataforma

- Use `ThreadPoolExecutor` com **fila limitada** e política de rejeição explícita; os atalhos `Executors.newFixedThreadPool` e `newCachedThreadPool` usam fila sem limite ou threads sem limite.
- CPU-bound: tamanho perto do número de CPUs **visíveis** (no container, a cota). I/O-bound: maior, ou virtual threads; confirme por medição, não por fórmula.
- `ForkJoinPool.commonPool()` é compartilhado (streams paralelos, `CompletableFuture` sem executor): não bloqueie nele; passe um executor próprio.
- Feche executors (`shutdown` + `awaitTermination`, ou `try-with-resources`, pois `ExecutorService` é `AutoCloseable` desde o JDK 19).

## Cancelamento, interrupção e timeouts

- Ao capturar `InterruptedException`, restaure a interrupção (`Thread.currentThread().interrupt()`) ou propague.
- Toda espera tem timeout: `future.get(t, unidade)`, `orTimeout`/`completeOnTimeout` no `CompletableFuture`, timeouts de cliente HTTP e de banco.
- `CompletableFuture.cancel` não interrompe a tarefa em execução.

## Structured concurrency (preview no 25, JEP 505)

`StructuredTaskScope.open()` com `fork`, `join` e `Joiner` para políticas; exige `--enable-preview` para compilar e executar. Use só com autorização; sem preview, `ExecutorService` de virtual threads em `try-with-resources`.

## Testes de concorrência

- Teste o invariante sob concorrência real (várias threads, laço repetido) e o cenário de interrupção e timeout.
- Para provar ausência de data race em código de baixo nível, use jcstress (OpenJDK).

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| API de `java.util.concurrent` | https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/package-summary.html |
| Structured concurrency | https://openjdk.org/jeps/505 |
| Testes de concorrência | https://github.com/openjdk/jcstress |
