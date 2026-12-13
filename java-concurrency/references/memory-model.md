# Java Memory Model (JLS capítulo 17)

Um programa sem **data race** (acessos conflitantes não ordenados por happens-before, sendo ao menos um escrita) se comporta como sequencialmente consistente (JLS §17.4.5). Com data race, leituras podem ver valores "inesperados".

## Relações happens-before (JLS §17.4.5)

| Ação A | happens-before ação B |
| --- | --- |
| Ação anterior na mesma thread (ordem do programa) | Ação posterior |
| Liberação (unlock) de um monitor | Toda aquisição posterior do mesmo monitor |
| Escrita em campo `volatile` | Toda leitura posterior do mesmo campo |
| `Thread.start()` | Toda ação da thread iniciada |
| Toda ação de uma thread | Retorno de `join()` sobre ela |
| Interrupção (`interrupt()`) | Detecção da interrupção pela thread interrompida |
| Fim do construtor (para campos `final`, JLS §17.5) | Leitura dos campos `final` por quem obtém a referência após a construção, se o `this` não escapou |

As classes de `java.util.concurrent` documentam garantias adicionais (por exemplo, colocar em uma fila concorrente happens-before retirar dela): leia a seção "Memory Consistency Properties" do pacote.

## Regras práticas

| Necessidade | Mecanismo |
| --- | --- |
| Uma thread escreve, outras leem um valor independente | `volatile` |
| Operação composta (verificar e agir, ler-modificar-escrever) | Lock, `synchronized` ou classe `Atomic*` (CAS) |
| Contador muito disputado | `LongAdder` |
| Objeto compartilhado depois de construído | Imutável com campos `final`, sem vazar `this` no construtor |
| Mapa compartilhado com atualização composta | `ConcurrentHashMap.compute`/`merge`, não `get` + `put` |

`volatile` não torna `x++` atômico. `synchronized` em objetos diferentes não protege o mesmo estado.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Modelo de memória | JLS SE 25, capítulo 17: https://docs.oracle.com/javase/specs/jls/se25/html/jls-17.html |
| Garantias de `java.util.concurrent` | Javadoc do pacote `java.util.concurrent` (seção Memory Consistency Properties): https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/package-summary.html |
| Guia de concorrência | https://docs.oracle.com/en/java/javase/25/core/concurrency.html |
