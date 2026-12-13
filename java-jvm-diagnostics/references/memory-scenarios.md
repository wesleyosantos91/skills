# Cenários de memória

## Mensagens de `OutOfMemoryError` (JDK 25)

| Mensagem | Área | Primeira evidência | Causas comuns |
| --- | --- | --- | --- |
| `Java heap space` | Heap | Log de GC (ocupação após GC sobe), heap dump autorizado | Vazamento, heap pequeno para o live set, pico de dados (consulta sem paginação) |
| `GC Overhead limit exceeded` | Heap | Log de GC: quase todo o tempo em GC | Live set próximo do máximo |
| `Requested array size exceeds VM limit` | Heap | Pilha da exceção | Array maior que o limite da VM |
| `Metaspace` | Nativa (metadados) | `jcmd VM.metaspace`, número de classes e loaders | Vazamento de class loader (redeploy, geração dinâmica de classes, proxies) |
| `Compressed class space` | Nativa | `VM.metaspace` | Muitas classes com ponteiros comprimidos |
| `Cannot reserve N bytes of direct buffer memory (allocated: X, limit: Y)` | Buffers diretos | Mensagem traz uso e limite; NMT categoria `Other`; métricas `jvm.buffer.*` | Netty, drivers, buffers não liberados, limite baixo |
| `unable to create native thread: possibly out of memory or process/resource limits reached` | Threads | Contagem de threads, `ulimit -u`, `pids.max` do cgroup | Vazamento de threads, pool sem limite, limite de processos |

No JDK 8, a mensagem de buffer direto era só `Direct buffer memory`.

## OOM kill do container (não é `OutOfMemoryError`)

| Evidência | Onde |
| --- | --- |
| Exit code 137, `OOMKilled: true` | `kubectl describe pod`, eventos do Kubernetes |
| Motivo de parada da task com erro de memória | Console ou API do ECS (stopped task errors) |
| RSS próximo do limite, heap folgado | Métricas do container × NMT |

Causa típica: soma de heap + memória não-heap + agentes acima do limite. Correção: medir cada parcela com NMT e RSS e ajustar heap ou limite com folga; não basta reduzir `-Xmx` às cegas.

## Vazamento de heap

1. Confirme a tendência: ocupação **após** GC cresce ao longo de horas com carga estável.
2. Compare dois histogramas de classes (autorizados) ou analise um heap dump no Eclipse MAT: dominator tree e caminho até a raiz de GC.
3. Corrija a posse (cache sem limite, listener não removido, `ThreadLocal` em pool, mapa estático).

## Vazamento nativo

1. Inicie com `-XX:NativeMemoryTracking=summary`; `jcmd <pid> VM.native_memory baseline`; depois `VM.native_memory summary.diff`.
2. Categoria que cresce dentro do NMT aponta o subsistema da JVM; RSS crescendo sem crescimento no NMT aponta biblioteca nativa (JNI, compressão, TLS) ou o alocador.
3. async-profiler `-e nativemem` rastreia alocações nativas por pilha.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Tipos de `OutOfMemoryError` e vazamentos | https://docs.oracle.com/en/java/javase/25/troubleshoot/troubleshooting-memory-leaks.html |
| Native Memory Tracking | https://docs.oracle.com/en/java/javase/25/troubleshoot/diagnostic-tools.html |
| Análise de heap dump | https://eclipse.dev/mat/ |
| OOM kill no Kubernetes | https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/ |
| Erros de task parada no ECS | https://docs.aws.amazon.com/AmazonECS/latest/developerguide/stopped-task-errors.html |
| Métricas de JVM | Micrometer/Actuator: https://docs.spring.io/spring-boot/reference/actuator/metrics.html ; OpenTelemetry: https://opentelemetry.io/docs/specs/semconv/runtime/jvm-metrics/ |
