---
name: java-concurrency
description: >-
  Exclusiva para Java (JDK 8 a 25). Projeta e revisa código concorrente correto e
  eficiente: Java Memory Model (happens-before, volatile, synchronized), locks,
  sincronizadores, coleções concorrentes, executors e dimensionamento de pools,
  CompletableFuture, virtual threads (diferenças entre 21 e 24+, pinning),
  scoped values, structured concurrency (preview), cancelamento, timeouts e
  limites de concorrência. Use ao escrever ou revisar código com threads,
  estado compartilhado ou paralelismo, ou ao avaliar virtual threads. Não use
  para investigar incidente em produção nem para tuning de GC.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Java Concurrency

## Objetivo

Código concorrente correto primeiro (sem data race, deadlock ou perda de cancelamento) e eficiente depois, com o mecanismo certo para o tipo de carga e limites explícitos para recursos escassos.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Versão do JDK e se preview é permitido | Leia o build; sem autorização, nada de `--enable-preview` |
| Tipo de carga: CPU-bound, I/O-bound ou mista | Meça ou pergunte; a escolha do modelo depende disso |
| Recursos escassos e seus limites (conexões de banco, cotas de APIs, memória) | Liste do código e da configuração; desconhecido é risco |
| Framework (Spring MVC, WebFlux, Quarkus, Kafka, SQS) | Leia o build; o framework define o modelo de threads |

## Fluxo de execução

1. **Estado compartilhado:** liste o que é mutável e compartilhado entre threads; prefira eliminar (imutabilidade, confinamento) antes de sincronizar.
2. **Correção:** para cada acesso compartilhado, aponte a relação happens-before que o protege (`references/memory-model.md`).
3. **Modelo de execução:** threads de plataforma com pool, virtual threads, ou reativo, conforme a carga (`references/virtual-threads.md`).
4. **Limites:** cada recurso escasso tem limite explícito (pool de conexões, semáforo, bulkhead, rate limit), independente do número de threads.
5. **Ciclo de vida:** timeouts, cancelamento e interrupção propagados; executors fechados; nenhuma thread órfã.
6. **Prova:** testes de concorrência e, para desempenho, medição com o mesmo workload (`references/executors-and-tools.md`).

## Regras de decisão

- Virtual threads ajudam carga I/O-bound com muita concorrência; **não** aceleram CPU-bound e não aumentam o limite do banco nem a CPU disponível.
- No JDK 24+, `synchronized` não causa mais pinning (JEP 491): não troque `synchronized` por `ReentrantLock` por causa de virtual threads nesses JDKs. No 21, o pinning em `synchronized` ainda existe.
- Ainda há pinning no 24+: código nativo (método nativo ou FFM) que chama de volta Java e bloqueia, bloqueio durante carga ou inicialização de classe. Diagnóstico: evento JFR `jdk.VirtualThreadPinned`.
- Nunca crie pool de virtual threads; limite concorrência com semáforo ou bulkhead.
- Em consumidores Kafka ou SQS, paralelismo não pode quebrar ordem por chave, commit de offset, acknowledgment, visibility timeout, idempotência nem backpressure.
- Structured concurrency é **preview** no JDK 25 (JEP 505); scoped values são finais no 25 (JEP 506).

## Restrições

- Não habilite preview sem autorização.
- Não habilite virtual threads de forma global em consumidores ou pipelines reativos sem analisar o modelo de threads do framework.
- Não use `Thread.sleep`, polling ou `volatile` como substituto de sincronização correta.

## Contrato de saída

Para revisão: achados com arquivo e linha, cenário concreto de falha (intercalação de threads), severidade e correção. Para projeto: modelo escolhido com justificativa pela carga, limites de cada recurso, estratégia de cancelamento e timeouts, e testes.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/memory-model.md` | Visibilidade, ordenação, `volatile`, `final`, publicação segura, data races |
| `references/virtual-threads.md` | Avaliar ou revisar virtual threads, pinning, `ThreadLocal`, scoped values, consumidores de mensagens |
| `references/executors-and-tools.md` | Escolher primitiva, dimensionar pools, `CompletableFuture`, structured concurrency, cancelamento, testes |
