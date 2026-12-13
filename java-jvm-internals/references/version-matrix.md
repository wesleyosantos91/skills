# O que mudou entre as versões LTS (8 → 25)

Todas as JEPs abaixo foram conferidas em openjdk.org (13/12/2026). Distribuições podem fazer backport de recursos para atualizações de versões antigas: confira no build em uso.

| Versão | Mudanças de runtime relevantes |
| --- | --- |
| 8 | PermGen removida, metaspace (JEP 122); CMS ainda existe; padrão Parallel |
| 9 | G1 padrão em server-class (JEP 248); módulos e loader platform (JEP 261); logging unificado (JEP 158) e de GC (JEP 271); code cache segmentado (JEP 197) |
| 10 | Full GC paralelo no G1 (JEP 307); AppCDS (JEP 310); detecção de container (JDK-8146115) |
| 11 | Java EE e CORBA removidos do JDK (JEP 320); JFR na OpenJDK (JEP 328); ZGC experimental |
| 12–16 | CDS padrão (JEP 341), CDS dinâmico (JEP 350), G1 devolve memória ociosa (JEP 346), CMS removido (JEP 363, 14), ZGC e Shenandoah em produção (JEPs 377 e 379, 15), cgroups v2 (JDK-8230305, 15), metaspace elástico (JEP 387, 16), encapsulamento forte por padrão (JEP 396, 16) |
| 17 | Encapsulamento forte dos internos do JDK (JEP 403); Security Manager depreciado (JEP 411) |
| 18–20 | UTF-8 padrão (JEP 400, 18); finalização depreciada (JEP 421, 18); CPU shares deixam de contar para o número de processadores (JDK-8281181, 19) |
| 21 | Virtual threads (JEP 444); ZGC geracional opcional (JEP 439); aviso para agentes carregados dinamicamente (JEP 451) |
| 22–24 | FFM API final (JEP 454, 22); region pinning no G1 (JEP 423, 22); ZGC geracional padrão (JEP 474, 23) e único (JEP 490, 24; `-XX:+ZGenerational` obsoleto); AOT class loading & linking (JEP 483, 24); virtual threads sincronizam sem pinning (JEP 491, 24); Security Manager desativado (JEP 486, 24); avisos de JNI (JEP 472) e de `sun.misc.Unsafe` (JEP 498) |
| 25 | Compact object headers produto (JEP 519); Shenandoah geracional produto (JEP 521); ergonomia de AOT em um passo (JEP 514) e perfil de métodos no AOT cache (JEP 515); scoped values finais (JEP 506); structured concurrency em quinta preview (JEP 505); porta x86 32 bits removida (JEP 503); JFR com amostragem de CPU-time experimental (JEP 509), amostragem cooperativa (JEP 518) e timing de métodos (JEP 520) |

## Ergonomia (JDK 25)

- Máquina "server-class": 2 ou mais processadores **e** 1792 MB ou mais de memória. Se não for, a JVM escolhe o Serial; se for, o G1 (guia de GC, Ergonomics).
- Heap inicial 1/64 e máximo 1/4 da memória visível (`InitialRAMPercentage` 1,5625 e `MaxRAMPercentage` 25).
- Medido em 13/12/2026 com Temurin 25.0.4 em Docker: `--cpus=0.25 -m 512m` e `--cpus=0.5 -m 1g` escolhem Serial com heap máximo de 128 e 256 MiB; `--cpus=2 -m 4g` escolhe G1 com 1 GiB. Cota de CPU fracionária arredonda para cima (`--cpus=1.5` → 2 processadores); `--cpu-shares` não altera a contagem.

## CDS e AOT cache

| Recurso | Versão | Como |
| --- | --- | --- |
| CDS padrão do JDK | 12+ | Automático |
| AppCDS e arquivo dinâmico | 10+ e 13+ | `-XX:ArchiveClassesAtExit=app.jsa`, depois `-XX:SharedArchiveFile=app.jsa` |
| AOT cache | 24+ (dois passos), 25 (um passo) | `-XX:AOTCacheOutput=app.aot` no treino, `-XX:AOTCache=app.aot` na execução; mesma versão de JDK e mesmo classpath |

AOT cache do HotSpot ≠ Spring AOT (processamento do contexto no build) ≠ GraalVM Native Image (executável nativo, sem JIT do HotSpot).

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| JEP de cada recurso | https://openjdk.org/jeps/0 |
| Recursos de cada release | https://openjdk.org/projects/jdk/25/ (troque o número) |
| Notas de migração do JDK 25 | https://docs.oracle.com/en/java/javase/25/migrate/ |
| Ergonomia | https://docs.oracle.com/en/java/javase/25/gctuning/ergonomics.html |
| Mudanças pontuais (bugs e ajustes de comportamento) | JDK Bug System: https://bugs.openjdk.org/ |
