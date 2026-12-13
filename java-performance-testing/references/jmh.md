# JMH (Java Microbenchmark Harness)

Versão de referência: `org.openjdk.jmh:jmh-core` 1.37 (Maven Central, 13/12/2026). Licença GPLv2 (os arquivos de fonte declaram a "Classpath" exception): use como dependência de teste, sem copiar código para o produto.

## Padrões (de `Defaults.java`)

| Parâmetro | Padrão |
| --- | --- |
| Modo | `Throughput`, em operações por segundo |
| Warmup | 5 iterações de 10 s |
| Medição | 5 iterações de 10 s |
| Forks | 5 |
| Threads | 1 |

## Anotações e modos

| Elemento | Uso |
| --- | --- |
| `@Benchmark` | Método medido; **retorne o resultado** ou consuma com `Blackhole` |
| `@State(Scope.Thread / Benchmark / Group)` | Estado do benchmark; escopo errado mede contenção que não existe ou esconde a que existe |
| `@Param` | Varre valores (tamanho de entrada, implementação) |
| `@Setup` / `@TearDown` (`Level.Trial`, `Iteration`, `Invocation`) | Preparação fora da medição; `Level.Invocation` adiciona custo e só serve para operações longas |
| `@Warmup`, `@Measurement`, `@Fork` | Sobrescrevem os padrões |
| `@BenchmarkMode` | `Throughput`, `AverageTime`, `SampleTime` (distribuição e percentis), `SingleShotTime` (frio, sem warmup) |
| `@OutputTimeUnit` | Unidade do resultado |

Profilers embutidos (`-prof <nome>`, lista do `ProfilerFactory`): `gc` (alocação por operação e GC), `stack`, `comp`, `cl`, `jfr`, `async` (async-profiler), `perf`, `perfnorm`, `perfasm` (Linux), `pauses`, `safepoints`, `mempool`.

## Erros clássicos

| Erro | Sintoma | Correção |
| --- | --- | --- |
| Dead code elimination | Resultado irrealmente rápido; o método não retorna nada | Retornar o valor ou `Blackhole.consume` |
| Constant folding | Entrada constante (`final` ou literal) calculada na compilação | Entrada em campo de `@State` não-final |
| Warmup insuficiente | Variação alta entre iterações iniciais | Aumentar warmup; olhar iteração a iteração |
| Fork único ou zero | Resultado dependente de perfil de outra execução | Manter forks (padrão 5) |
| Laço manual dentro do benchmark | O JIT otimiza o laço | Deixe o JMH controlar as invocações |
| Estado compartilhado errado | Contenção falsa ou ausente | Escopo de `@State` coerente com a pergunta |
| `System.currentTimeMillis` ou `nanoTime` manual | Medição sem controle de JIT e warmup | Usar JMH |
| Comparar máquinas ou JDKs diferentes sem controle | Diferença atribuída à causa errada | Mesmo hardware, uma variável |

Leia o erro (`± error`) do resultado: diferenças dentro dele não são diferenças.

## JOL (layout de objetos)

`org.openjdk.jol:jol-core` 0.17: `ClassLayout.parseClass(X.class).toPrintable()` mostra header, campos, alinhamento e tamanho; útil para avaliar compact object headers (`-XX:+UseCompactObjectHeaders`, JDK 25) e estruturas com milhões de instâncias. GPLv2: use como ferramenta de teste, fora do artefato de produção.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Exemplos oficiais (cada armadilha) | https://github.com/openjdk/jmh/tree/master/jmh-samples/src/main/java/org/openjdk/jmh/samples |
| JMH | https://github.com/openjdk/jmh |
| JOL | https://github.com/openjdk/jol |
| async-profiler | https://github.com/async-profiler/async-profiler |
