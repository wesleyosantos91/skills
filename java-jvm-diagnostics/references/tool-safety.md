# Ferramentas: impacto, disponibilidade e segurança

O impacto declarado vem do próprio `jcmd <pid> help <comando>` (conferido nos JDKs 17, 21 e 25 em 13/12/2026). A classe operacional acrescenta o risco de dados e de pausa.

| Comando | Impacto (jcmd) | Classe operacional | Disponível |
| --- | --- | --- | --- |
| `jcmd <pid> VM.version`, `VM.flags`, `VM.info`, `VM.uptime` | Low | Observação | 8+ |
| `jcmd <pid> GC.heap_info` | Medium | Observação | 8+ (presente no 8u472) |
| `jcmd <pid> VM.metaspace` | Medium (número de classes) | Observação | 11+ |
| `jcmd <pid> VM.native_memory summary` | Medium | Observação (exige NMT ligado na inicialização) | 8+ |
| `jcmd <pid> Thread.print` | Medium (número de threads) | Diagnóstico moderado (pode conter dados em nomes e mensagens) | 8+ |
| `jcmd <pid> Thread.dump_to_file -format=json <arq>` | Medium | Diagnóstico moderado; inclui virtual threads | 21+ |
| `jcmd <pid> Thread.vthread_scheduler` | Low | Observação | 25 |
| `jcmd <pid> JFR.start` / `JFR.dump` / `JFR.stop` / `JFR.check` | Medium (conforme as configurações) / Low | Diagnóstico moderado; gravação pode conter dados sensíveis | 11+ (8 com JFR em builds que o incluem) |
| `jcmd <pid> JFR.view <view>` | Medium | Diagnóstico moderado | 21+ |
| `jcmd <pid> Compiler.codecache` | Low | Observação | 8+ |
| `jcmd <pid> GC.class_histogram` | High (heap) | Intrusivo (pausa) | 8+ |
| `jcmd <pid> GC.heap_dump <arq>` | High; pede Full GC, salvo `-all` | Intrusivo: pausa, disco do tamanho do heap, **dados sensíveis** | 8+ |
| `jcmd <pid> GC.run` | Medium | Restrito: não é diagnóstico nem correção | 8+ |
| `jcmd <pid> VM.set_flag` | Low | Restrito: altera a VM em execução | 8+ |
| `jstack`, `jmap`, `jstat`, `jps` | — | Equivalentes antigos; prefira `jcmd` | Só em JDK, não em JRE |

## Disponibilidade

- Imagens JRE, distroless ou jlink mínimas podem não ter `jcmd`, `jfr` nem `jstack`. Alternativas: JFR ligado na inicialização (`-XX:StartFlightRecording`), endpoints do framework (Actuator `threaddump` e `heapdump`, expostos só com autorização e protegidos), container efêmero de depuração com JDK compatível.
- `jcmd` precisa rodar como o mesmo usuário do processo e enxergar o mesmo namespace; em ECS use ECS Exec, em Kubernetes `kubectl exec` ou container efêmero.
- async-profiler precisa de `perf_event_open`, bloqueado pelo seccomp padrão do Docker: use `--fdtransfer`, o modo `-e ctimer` ou rode a partir do host (documentação do async-profiler). Não afrouxe seccomp em produção sem autorização.

## Cuidados com artefatos

| Artefato | Contém | Regra |
| --- | --- | --- |
| Heap dump | Todo objeto vivo: tokens, senhas, dados pessoais | Autorização, local cifrado, retenção curta, descarte registrado; nunca para fora do ambiente sem aprovação |
| Thread dump | Nomes de threads, parâmetros em pilhas | Revise antes de compartilhar |
| JFR | Propriedades do sistema, variáveis de ambiente, argumentos, eventos | Trate como sensível |

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Comandos e opções do `jcmd` | https://docs.oracle.com/en/java/javase/25/docs/specs/man/jcmd.html ou `jcmd <pid> help <comando>` |
| Ferramentas de diagnóstico | https://docs.oracle.com/en/java/javase/25/troubleshoot/diagnostic-tools.html |
| async-profiler em container | https://github.com/async-profiler/async-profiler/blob/master/docs/ProfilingInContainer.md |
| ECS Exec | https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-exec.html |
