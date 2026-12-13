# Startup, warm-up e JIT

| Técnica | O que faz | Requisitos e cuidados |
| --- | --- | --- |
| CDS padrão | Classes do JDK pré-processadas | Automático desde o JDK 12 (JEP 341) |
| AppCDS / CDS dinâmico | Classes da aplicação | `-XX:ArchiveClassesAtExit` (13+); mesmo classpath |
| AOT cache (HotSpot) | Classes carregadas e ligadas (24+) e perfil de métodos (25+) | Treino representativo; mesma versão de JDK e mesmo classpath; `-XX:AOTCacheOutput` (25) e `-XX:AOTCache` |
| Spring Boot + AOT cache | Treino com `-Dspring.context.exit=onRefresh` na forma extraída do jar | Spring Boot recomenda AOT cache no Java 25+ e CDS antes disso; o cache só tem efeito com o jar extraído (`-Djarmode=tools ... extract`) |
| Spring AOT | Processa o contexto no build (gera código e metadados) | Restringe condicionais em tempo de execução; necessário para Native Image |
| Quarkus | Trabalho de framework no build | No Quarkus 4, `quarkus.package.jar.aot.enabled` substitui as propriedades antigas de AppCDS |
| CRaC | Checkpoint e restore de um processo aquecido | Exige JDK com suporte a CRaC e tratamento de recursos (conexões, segredos) no checkpoint |
| GraalVM Native Image | Executável nativo, mundo fechado | Startup e memória menores; sem JIT do HotSpot (pico pode ser menor), build lento, reflexão exige metadados. Decisão arquitetural |

Project Leyden é o projeto da OpenJDK que entrega esses recursos de AOT por JEPs (483, 514, 515); use só o que está em JEP entregue na versão em uso.

## JIT

- Warm-up é o tempo até o código quente chegar ao C2: meça latência por janela desde o início, não só no regime.
- Code cache cheio desliga o JIT (aviso no log): `jcmd <pid> Compiler.codecache`.
- Deoptimizações repetidas aparecem em `jfr view deoptimizations-by-reason`.
- Não use flags internas de compilação (thresholds, limites de inlining) sem evidência e autorização.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| AOT cache | https://openjdk.org/jeps/483 , https://openjdk.org/jeps/514 e https://openjdk.org/jeps/515 |
| Spring Boot: AOT cache, CDS e empacotamento eficiente | https://docs.spring.io/spring-boot/reference/packaging/aot-cache.html e https://docs.spring.io/spring-boot/reference/packaging/efficient.html |
| Spring AOT | https://docs.spring.io/spring-boot/reference/packaging/aot.html |
| Quarkus (desempenho e medição) | https://quarkus.io/performance/ e https://quarkus.io/guides/performance-measure |
| Mudanças de propriedades no Quarkus 4 | https://github.com/quarkusio/quarkus/wiki/Migration-Guide-4.0 |
| Project Leyden | https://openjdk.org/projects/leyden/ |
| CRaC | https://openjdk.org/projects/crac/ e https://docs.spring.io/spring-framework/reference/integration/checkpoint-restore.html |
| Native Image | https://www.graalvm.org/latest/reference-manual/native-image/ |
