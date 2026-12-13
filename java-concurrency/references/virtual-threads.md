# Virtual threads

| Versão | Estado |
| --- | --- |
| 19, 20 | Preview (JEPs 425 e 436) |
| 21 | Final (JEP 444); `synchronized` com bloqueio dentro **fixa** (pin) a carrier thread |
| 24+ | `synchronized` não fixa mais (JEP 491); `jdk.tracePinnedThreads` removida, sem efeito |
| 25 | Scoped values finais (JEP 506); structured concurrency em preview (JEP 505); `jcmd <pid> Thread.vthread_scheduler` e `jfr view pinned-threads` |

## Quando usar

| Carga | Virtual threads? |
| --- | --- |
| Muitas requisições simultâneas com I/O bloqueante (HTTP, JDBC, chamadas remotas) | Sim, candidato forte; meça |
| CPU-bound | Não ajuda: o paralelismo é limitado pelos núcleos |
| Já reativo e não bloqueante (WebFlux, Vert.x) | Ganho incerto; não misture sem motivo |
| Consumidor de mensagens com ordem por partição ou grupo | Só com processamento que preserve ordem, offset e acknowledgment |

## Pinning que ainda existe no JDK 24+ (JEP 491)

- Código nativo (método nativo ou FFM) que chama de volta Java e bloqueia.
- Bloqueio ao resolver uma classe que está sendo carregada, dentro de inicializador de classe, ou esperando outra thread inicializar uma classe.

Detecte com o evento JFR `jdk.VirtualThreadPinned` (no 24+ ele informa o motivo e a carrier).

## Regras

- **Não crie pool de virtual threads:** use `Executors.newVirtualThreadPerTaskExecutor()`; para limitar concorrência, `Semaphore` ou bulkhead (JEP 444).
- **Recursos escassos continuam escassos:** 10 mil virtual threads disputando 20 conexões esperam o pool. Dimensione o pool pelo banco e limite a concorrência antes dele.
- **`ThreadLocal`:** cada virtual thread tem o seu; cache caro em `ThreadLocal` vira milhares de cópias. Prefira scoped values (25) para contexto imutável.
- **Propagação de contexto** (MDC, trace, segurança): confira se o framework propaga para a virtual thread.
- **Spring Boot:** `spring.threads.virtual.enabled=true` exige Java 21+; a documentação recomenda Java 24+ e alerta para pinning.
- **Quarkus:** `@RunOnVirtualThread` por endpoint ou método; o guia oficial diz que virtual threads servem para cargas I/O-bound.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Conceito e regras | https://openjdk.org/jeps/444 e https://docs.oracle.com/en/java/javase/25/core/virtual-threads.html |
| Pinning no 24+ | https://openjdk.org/jeps/491 |
| Scoped values | https://openjdk.org/jeps/506 |
| Spring Boot | https://docs.spring.io/spring-boot/reference/features/spring-application.html (seção Virtual threads) |
| Quarkus | https://quarkus.io/guides/virtual-threads |
