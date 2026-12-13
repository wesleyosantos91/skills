# Áreas de memória da JVM (HotSpot)

A JVMS define de forma abstrata heap, method area, pilhas da JVM, pilhas nativas, pc registers e run-time constant pool. A organização concreta abaixo é do HotSpot.

| Área | Contém | Limite principal |
| --- | --- | --- |
| Heap Java | Objetos e arrays | `-Xmx` ou `-XX:MaxRAMPercentage` (padrão 25% da memória visível) |
| Metaspace | Metadados de classes (substituiu a PermGen no JDK 8, JEP 122) | `-XX:MaxMetaspaceSize` (sem limite por padrão) |
| Compressed class space | Parte do metaspace para ponteiros de classe comprimidos | `-XX:CompressedClassSpaceSize` |
| Code cache | Código compilado pelo JIT | `-XX:ReservedCodeCacheSize` (240 MB padrão com tiered, JDK 25) |
| Pilhas de thread | Frames de cada thread de plataforma | `-Xss` (Linux/x64: 1024 KB; Linux/AArch64: 2048 KB) |
| Buffers diretos (NIO) | `ByteBuffer.allocateDirect`, usados por Netty e drivers | `-XX:MaxDirectMemorySize` (sem valor: escolha automática da JVM) |
| Memória nativa da JVM e de bibliotecas | GC (estruturas como remembered sets), JIT, símbolos, JNI, `malloc` de bibliotecas, agentes | Sem limite único; parte é visível pelo Native Memory Tracking |

Consequência: **memória do processo ≠ heap**. Dimensionar o container pelo `-Xmx` leva a OOM kill do container sem `OutOfMemoryError` na JVM.

## Heap por coletor

| Coletor | Organização | Disponível |
| --- | --- | --- |
| Serial, Parallel | Gerações contíguas: young (eden + 2 survivors) e old | Todas as LTS |
| G1 | Regiões de tamanho fixo com papéis (eden, survivor, old, humongous); objeto ≥ metade da região é humongous | Padrão em "server-class" desde o JDK 9 (JEP 248) |
| ZGC | Regiões de tamanhos variados; geracional opcional no 21 (JEP 439), padrão no 23 (JEP 474), único modo no 24 (JEP 490) | Produção desde o JDK 15 (JEP 377) |
| Shenandoah | Regiões; compactação concorrente; modo geracional produto no 25 (JEP 521) | Produção desde o 15 (JEP 379); **não** listado no guia de GC da Oracle: confira se o build da distribuição inclui |
| Epsilon | Não recupera memória | Só para testes e benchmarks |

## Objetos

- **Header**: mark word + ponteiro de classe. **Compressed oops** reduzem referências a 32 bits com heap até cerca de 32 GB; acima disso, ficam desligados.
- **Compact object headers** (JEP 450 experimental no 24; JEP 519 produto no 25): `-XX:+UseCompactObjectHeaders`, desligado por padrão no 25; reduz em média 4 bytes por objeto (man page do `java`, JDK 25).
- **TLAB**: cada thread aloca num buffer próprio dentro do eden, sem sincronização; alocação fora da TLAB é mais lenta e aparece no JFR.
- Para medir o layout real de uma classe: JOL (`org.openjdk.jol:jol-core`).

## Reservada, comprometida, residente

| Termo | Significado | Onde ver |
| --- | --- | --- |
| Reservada | Espaço de endereços reservado, sem memória física | `jcmd <pid> VM.native_memory summary`, `GC.heap_info` |
| Comprometida | Garantida pelo SO para a JVM | Mesmas fontes |
| Residente (RSS) | Páginas efetivamente na RAM | `/proc/<pid>/status` (`VmRSS`), métricas do container |
| Usada | Ocupada por dados vivos ou lixo ainda não coletado | `GC.heap_info`, logs de GC |

O limite do container incide sobre a memória residente do grupo de processos (e cache de página, conforme o cgroup), não sobre o reservado.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Áreas de dados em tempo de execução | JVMS §2.5: https://docs.oracle.com/javase/specs/jvms/se25/html/jvms-2.html |
| Coletores disponíveis e ergonomia | https://docs.oracle.com/en/java/javase/25/gctuning/available-collectors.html e https://docs.oracle.com/en/java/javase/25/gctuning/ergonomics.html |
| Flags e padrões | https://docs.oracle.com/en/java/javase/25/docs/specs/man/java.html |
| Native Memory Tracking | https://docs.oracle.com/en/java/javase/25/troubleshoot/diagnostic-tools.html |
| Layout de objetos | https://github.com/openjdk/jol |
| Compact object headers | https://openjdk.org/jeps/519 |
