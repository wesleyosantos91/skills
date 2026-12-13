# Flags da JVM: finalidade, versão e risco

Padrões conferidos com `-XX:+PrintFlagsFinal` nos JDKs 8, 11, 17, 21 e 25 (Temurin/Oracle, 13/12/2026) e na man page do `java` do JDK 25. Flags de container só existem no Linux. Proponha **uma** flag por experimento, com rollback = remover a flag.

| Flag | Finalidade | Versão / GC | Padrão | Risco e evidência necessária |
| --- | --- | --- | --- | --- |
| `-Xmx` / `-Xms` | Heap máximo / inicial | Todas | Ergonomia | `-Xms = -Xmx` aumenta RSS desde o início; prove necessidade (resize custoso) |
| `-XX:MaxRAMPercentage` | Heap máximo como % da memória visível | 10+ e atualizações do 8 (presente no 8u472) | 25 | Percentual alto deixa pouco para memória não-heap: OOM kill do container |
| `-XX:InitialRAMPercentage` | Heap inicial como % | Idem | 1,5625 | Só afeta o começo; justifique com resize medido |
| `-XX:MinRAMPercentage` | **Heap máximo** para memória pequena (heap de cerca de 125 MB), não heap mínimo | Idem | 50 | Confundir com "mínimo" é erro comum |
| `-XX:ActiveProcessorCount` | Força o número de CPUs vistas (pools de GC, ForkJoinPool) | 10+ e atualizações do 8 (presente no 8u472) | -1 (automático) | Valor acima da cota gera threads disputando CPU e throttling |
| `-XX:+UseContainerSupport` | Detecção de limites do container | Linux; ligado por padrão | true | Não desligue; confira com `-XshowSettings:system -version` (Linux; conferido no 17 e no 25) ou `-Xlog:os+container=info` |
| `-Xss` | Pilha de thread de plataforma | Todas | Linux/x64 1024 KB; AArch64 2048 KB | Menor: `StackOverflowError`; maior: memória × número de threads |
| `-XX:MaxGCPauseMillis` | Meta de pausa | G1 (padrão 200 ms) | 200 | Meta mais baixa aumenta CPU de GC |
| `-XX:ParallelGCThreads` / `-XX:ConcGCThreads` | Threads de GC em pausa / concorrentes | Dependem do coletor | Derivados das CPUs | Ajuste só com CPU de GC medida |
| `-XX:InitiatingHeapOccupancyPercent` | Início da marcação concorrente | G1 | 45 (adaptativo) | Raramente necessário |
| `-XX:MaxMetaspaceSize` | Limite do metaspace | 8+ | Sem limite | Limite baixo: `OutOfMemoryError: Metaspace`; útil para conter vazamento de classes |
| `-XX:MaxDirectMemorySize` | Limite de buffers diretos NIO | Todas | Escolha automática | Netty e drivers usam muito; limite baixo: `OutOfMemoryError: Direct buffer memory` |
| `-XX:ReservedCodeCacheSize` | Limite do code cache | Todas | 240 MB (tiered) | Code cache cheio desliga o JIT: evidência no log |
| `-XX:SoftMaxHeapSize` | Alvo flexível de heap (manageable) | Presente no 17, 21 e 25 | = heap máximo | Efeito depende do coletor: confirme na documentação da versão antes de usar |
| `-XX:+UseCompactObjectHeaders` | Headers compactos (−4 bytes por objeto em média) | Produto no 25 (JEP 519); experimental no 24 | false | Meça footprint e CPU; teste bibliotecas que usam `Unsafe` ou layout |
| `-XX:+ExitOnOutOfMemoryError` | Encerra a JVM no primeiro `OutOfMemoryError` | 8 a 25 | false | Útil com orquestrador que reinicia; perde o estado de diagnóstico se não houver dump |
| `-XX:+HeapDumpOnOutOfMemoryError` + `-XX:HeapDumpPath` | Dump do heap no OOM de heap | Todas | false | Arquivo do tamanho do heap e com dados sensíveis: disco, local seguro e retenção definidos |
| `-Xlog:gc*` | Log unificado de GC | 9+ (no 8: `-XX:+PrintGCDetails`) | Desligado | Baixo custo; defina arquivo e rotação (`-Xlog:gc*:file=gc.log:time,uptime:filecount=5,filesize=20m`) |

Flags removidas não devem aparecer em recomendação: CMS (`-XX:+UseConcMarkSweepGC`, removido no 14), PermGen (`-XX:MaxPermSize`, sem efeito desde o 8), `-XX:+ZGenerational` (obsoleta no 24).

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Todas as opções e padrões do JDK 25 | https://docs.oracle.com/en/java/javase/25/docs/specs/man/java.html |
| Flags da versão exata em uso | `java -XX:+PrintFlagsFinal -version` no próprio runtime |
| Logging unificado | Seção "Enable Logging with the JVM Unified Logging Framework" da man page acima |
