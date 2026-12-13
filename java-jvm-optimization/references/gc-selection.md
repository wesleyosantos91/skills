# Seleção e ajuste de coletor

## Ponto de partida oficial (guia de GC da Oracle, JDK 25)

"A menos que a aplicação tenha requisitos de pausa bem estritos, rode primeiro e deixe a VM escolher o coletor." Depois, como **ponto de partida**:

| Situação | Coletor sugerido pelo guia |
| --- | --- |
| Conjunto de dados pequeno (até cerca de 100 MB) | Serial (`-XX:+UseSerialGC`) |
| Um processador e sem requisito de pausa | Serial |
| Desempenho de pico primeiro, pausas de 1 s ou mais aceitáveis | Deixe a VM escolher, ou Parallel (`-XX:+UseParallelGC`) |
| Tempo de resposta mais importante que throughput | G1 (`-XX:+UseG1GC`) |
| Tempo de resposta prioridade alta | ZGC (`-XX:+UseZGC`) |

Shenandoah (`-XX:+UseShenandoahGC`) não aparece no guia da Oracle; existe em builds da OpenJDK de outras distribuições. Confira com `java -XX:+UseShenandoahGC -version` no build em uso.

## Sinais e o que olhar

| Sinal | Onde medir | Leitura |
| --- | --- | --- |
| Taxa de alocação | JFR (`allocation-by-site`, `thread-allocation`), log de GC | Alocação alta aumenta frequência de young GC; reduzir alocação costuma ganhar mais que trocar coletor |
| Taxa de promoção (young → old) | Log de GC (ocupação da old antes e depois de cada young GC) | Promoção alta enche a old e antecipa ciclos concorrentes ou Full GC |
| Live set (ocupação após GC completo ou marcação) | Log de GC | Define o heap mínimo viável; heap pouco acima do live set causa GC contínuo |
| Pausas por percentil | `-Xlog:gc*`, `jfr view gc-pauses` | Compare com o SLO, não com média |
| CPU do GC concorrente | `jfr view gc-cpu-time` (JDK 25), threads de GC no profiler | Coletores concorrentes trocam pausa por CPU: em container com pouca CPU, isso compete com a aplicação |
| Humongous (G1) | Log de GC | Objetos ≥ metade da região; fragmentação e Full GC |
| Evacuation failure → Full GC (G1) | Log de GC | Pelo guia do G1, a Full GC costuma ser precedida de evacuation failure: alocação mais rápida do que a coleta consegue recuperar |
| Allocation stall (ZGC) | Log de GC, JFR | A aplicação alocou mais rápido que o ZGC recupera: falta heap ou CPU para o GC |

## Regras

- `-XX:MaxGCPauseMillis` (G1, padrão 200 ms) é meta, não garantia; reduzir costuma aumentar frequência e CPU de GC.
- `-XX:InitiatingHeapOccupancyPercent` (G1, padrão 45) é só o valor inicial; o G1 ajusta adaptativamente.
- Em container com 1 vCPU visível ou menos de 1792 MB, a ergonomia do JDK 25 escolhe Serial. Trocar por G1 ou ZGC nesse ambiente pode piorar latência por disputa de CPU: meça.
- Compare coletores com o mesmo heap, mesma CPU, mesmo workload e várias execuções.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Visão geral e escolha | https://docs.oracle.com/en/java/javase/25/gctuning/available-collectors.html |
| Ajuste do G1 (humongous, Full GC, latência, throughput) | https://docs.oracle.com/en/java/javase/25/gctuning/garbage-first-garbage-collector-tuning.html |
| Ergonomia | https://docs.oracle.com/en/java/javase/25/gctuning/ergonomics.html |
| ZGC geracional | https://openjdk.org/jeps/474 e https://openjdk.org/jeps/490 |
| Shenandoah geracional | https://openjdk.org/jeps/521 |
| Melhorias de desempenho do JDK 25 | https://inside.java/2025/10/20/jdk-25-performance-improvements/ |
