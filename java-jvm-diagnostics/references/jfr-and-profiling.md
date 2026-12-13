# JFR, async-profiler, flame graphs e logs de GC

## JFR

```bash
jcmd <pid> JFR.start name=diag settings=default duration=5m filename=/caminho/seguro/diag.jfr
jcmd <pid> JFR.check
jcmd <pid> JFR.dump name=diag filename=/caminho/seguro/diag.jfr
jcmd <pid> JFR.stop name=diag
jfr summary diag.jfr          # tipos e contagem de eventos
jfr view hot-methods diag.jfr # JDK 21+
jfr print --events jdk.GarbageCollection diag.jfr
```

Views úteis do `jfr view` (lista conferida no JDK 25): `gc-pauses`, `gc-cpu-time`, `hot-methods`, `cpu-time-hot-methods`, `allocation-by-site`, `allocation-by-class`, `contention-by-site`, `pinned-threads`, `safepoints`, `deoptimizations-by-reason`, `container-cpu-throttling`, `container-memory-usage`, `exception-by-type`, `latencies-by-type`, `memory-leaks-by-class`, `native-memory-committed`. Use `jfr view <view> <arquivo>`; `jfr help view` lista todas.

`settings=default` é o perfil de baixo custo; `profile` coleta mais e custa mais. Para gravação contínua desde a inicialização: `-XX:StartFlightRecording=settings=default,maxage=1h,filename=...`.

## async-profiler

| Modo | Para |
| --- | --- |
| `-e cpu` | Onde a CPU é gasta (inclui código nativo e da VM) |
| `-e alloc` | Quem aloca |
| `-e lock` | Contenção de locks |
| `-e wall` | Tempo de parede de todas as threads (I/O, espera) |
| `-e nativemem` | Alocações nativas e vazamentos |
| `-e ctimer` | Alternativa sem `perf_event_open` em container |

## Ler um flame graph

- Eixo vertical: pilha (base = entrada da thread); largura: proporção de amostras. A ordem horizontal é alfabética, **não** temporal.
- Procure os **platôs largos no topo**: é onde o tempo é gasto de fato.
- Compare dois gráficos (antes e depois) com o mesmo modo e duração; não compare CPU com wall-clock.

## Logs de GC

Ative com `-Xlog:gc*:file=gc.log:time,uptime:filecount=5,filesize=20m` (9+). Leia: tipo e causa de cada pausa, duração, ocupação antes e depois, `To-space exhausted`/evacuation failure (G1), `Allocation Stall` (ZGC), Full GC e sua causa (`System.gc()` explícito não significa heap esgotado).

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Ferramenta `jfr` (summary, print, view) | https://docs.oracle.com/en/java/javase/25/docs/specs/man/jfr.html |
| JDK Mission Control | https://github.com/openjdk/jmc |
| async-profiler (modos, opções) | https://github.com/async-profiler/async-profiler/blob/master/docs/ProfilingModes.md |
| Logging unificado | https://docs.oracle.com/en/java/javase/25/docs/specs/man/java.html |
| VisualVM | https://visualvm.github.io/ |
