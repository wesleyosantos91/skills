# Memória e CPU em container

## Orçamento de memória do container

```text
limite do container ≥ heap máximo
                     + metaspace + compressed class space
                     + code cache
                     + pilhas (threads de plataforma × -Xss)
                     + buffers diretos e mapeados
                     + memória nativa da JVM (GC, JIT, símbolos) e de bibliotecas
                     + agentes (APM, OpenTelemetry) e outros processos do container
                     + folga para picos
```

Arquivos mapeados em memória (`FileChannel.map`) e bibliotecas JNI também contam no RSS. Com vários processos compartilhando páginas, o RSS soma páginas compartilhadas; PSS (`/proc/<pid>/smaps_rollup`) as divide entre os processos.

Meça cada parcela com Native Memory Tracking (`-XX:NativeMemoryTracking=summary` na inicialização, `jcmd <pid> VM.native_memory summary`) e o RSS do processo. NMT não vê alocações nativas de bibliotecas fora da JVM: compare o total do NMT com o RSS.

| Evento | Quem gera | Evidência |
| --- | --- | --- |
| `java.lang.OutOfMemoryError` | A JVM (heap, metaspace, buffers diretos, threads) | Mensagem no log da aplicação, dump se configurado |
| OOM kill do container | O kernel, ao exceder o limite do cgroup | Exit code 137, `OOMKilled` no Kubernetes, motivo de parada da task no ECS; nenhuma exceção Java |

## CPU

- A JVM conta processadores pela **cota** do cgroup (arredondando para cima: `--cpus=1.5` → 2), não por shares/requests (JDK-8281181, JDK 19). Medido em 13/12/2026 com Temurin 25.
- No Kubernetes, `limits.cpu` vira cota e é aplicado por **throttling**; `requests.cpu` vira peso de escalonamento. Sem limite de CPU, a JVM vê as CPUs do nó.
- Throttling: leia `cpu.stat` do cgroup v2 (`nr_throttled`, `throttled_usec`) ou a métrica equivalente da plataforma; no JFR do 25, a view `container-cpu-throttling`.
- Confira o que a JVM enxerga dentro da task ou do pod: `java -XshowSettings:system -version`.

## Cenários de benchmark no ECS Fargate (combinações válidas, não recomendação)

Combinações conferidas na documentação do ECS (13/12/2026). Ergonomia medida em Docker com Temurin 25 e os mesmos limites; confirme dentro da task real, porque a forma como a plataforma expõe a cota pode diferir.

| Task | Coletor escolhido pela ergonomia (JDK 25) | Heap máximo padrão (25%) | O que testar |
| --- | --- | --- | --- |
| 0,25 vCPU / 512 MiB | Serial | 128 MiB | Se o live set cabe; startup; `MaxRAMPercentage` maior com NMT provando a folga |
| 0,25 vCPU / 1 GiB | Serial (CPU < 2) | 256 MiB | Mesmo, com mais folga nativa |
| 0,5 vCPU / 1 GiB | Serial | 256 MiB | Throttling em picos e no startup |
| 1 vCPU / 2 GiB | Serial (1 CPU visível) | 512 MiB | Serial × G1 com o mesmo heap |
| 2 vCPU / 4 GiB | G1 | 1 GiB | G1 × Parallel × ZGC conforme SLO |
| 4 vCPU / 8 GiB | G1 | 2 GiB | Densidade e custo por requisição |
| 4 vCPU / 16 GiB | G1 | 4 GiB | Só se o live set justificar; custo |

Fargate aceita também ARM64 (Graviton): compare arquitetura com o mesmo JDK, mesma imagem multi-arquitetura e mesmo workload.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Combinações de CPU e memória do Fargate | https://docs.aws.amazon.com/AmazonECS/latest/developerguide/fargate-tasks-services.html |
| Parâmetros da task definition | https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task_definition_parameters.html |
| Dimensionamento de tasks Fargate | https://docs.aws.amazon.com/AmazonECS/latest/developerguide/fargate-task-size-best-practice.html |
| Requests, limits, throttling e OOM no Kubernetes | https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/ |
| `cpu.max` e `cpu.stat` (cgroup v2) | https://docs.kernel.org/admin-guide/cgroup-v2.html |
| Native Memory Tracking | https://docs.oracle.com/en/java/javase/25/troubleshoot/diagnostic-tools.html |
| RSS, PSS e `smaps_rollup` | https://docs.kernel.org/filesystems/proc.html |
