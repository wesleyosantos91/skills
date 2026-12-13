# Execução: class loading, interpretador e JIT

## Carga, ligação e inicialização (JVMS, capítulo 5)

| Fase | O que acontece | Origem |
| --- | --- | --- |
| Loading | Um class loader encontra os bytes e cria a classe | JVMS |
| Linking: verification | Verificação estrutural do bytecode | JVMS |
| Linking: preparation | Campos estáticos recebem valores padrão | JVMS |
| Linking: resolution | Referências simbólicas viram diretas (pode ser tardia) | JVMS |
| Initialization | Executa `<clinit>`: inicializadores estáticos, na primeira utilização ativa | JVMS |

Hierarquia de loaders a partir do JDK 9 (JEP 261, sistema de módulos): **bootstrap** (classes centrais), **platform** (substitui o antigo *extension*), **application/system** (classpath e module path). A delegação ao pai é o modelo padrão, não uma regra da JVMS; servidores de aplicação e frameworks quebram a delegação de propósito.

## Interpretador e compilação em camadas (HotSpot)

Níveis, conforme `compilationPolicy.hpp` do HotSpot:

| Nível | Executor |
| --- | --- |
| 0 | Interpretador (coleta perfil) |
| 1 | C1 com otimização completa, sem perfil |
| 2 | C1 com contadores de invocação e de laço |
| 3 | C1 com perfil completo |
| 4 | C2, otimização guiada pelo perfil |

Caminho típico: 0 → 3 → 4. Métodos triviais podem ir para o nível 1. Desligar a compilação em camadas reduz o code cache padrão de 240 MB para 48 MB (man page do `java`, JDK 25).

| Mecanismo | O que é | Consequência prática |
| --- | --- | --- |
| OSR (on-stack replacement) | Troca a execução de um laço longo, em andamento, para código compilado | Explica por que um laço em `main` fica rápido sem o método ser chamado de novo |
| Deoptimização | Volta ao interpretador quando uma suposição especulativa falha (tipo novo, classe carregada) | Picos de latência depois de mudança de perfil; aparece nos eventos de deoptimização do JFR |
| Inlining | Copia o corpo do método chamado no chamador | Base das demais otimizações; limitado por tamanho de bytecode e profundidade |
| Escape analysis | Prova que o objeto não escapa do método ou da thread | Permite **scalar replacement** (objeto vira variáveis locais, sem alocação no heap) e eliminação de locks |
| Dead code elimination e constant folding | Remove cálculo sem efeito e resolve constantes na compilação | É o motivo de microbenchmarks ingênuos medirem nada |

Code cache segmentado (JEP 197, JDK 9): regiões para código não-método, perfilado e não perfilado. Code cache cheio desliga o compilador; o aviso aparece no log da JVM.

## Safepoints (HotSpot)

Ponto em que todas as threads Java estão em estado conhecido, para operações da VM (algumas fases de GC, deoptimização em massa, revogação, dumps). O tempo para **chegar** ao safepoint (time-to-safepoint) soma à pausa: laços longos sem ponto de verificação atrasam todas as threads. Observe com `-Xlog:safepoint` e com a view `safepoints` do `jfr view` (JDK 21+).

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Class file, instruções, carga e ligação | JVMS SE 25: https://docs.oracle.com/javase/specs/jvms/se25/html/index.html |
| Políticas de compilação do HotSpot | Código-fonte: https://github.com/openjdk/jdk/tree/master/src/hotspot (`share/compiler/compilationPolicy.hpp`) |
| Opções do launcher e da VM | https://docs.oracle.com/en/java/javase/25/docs/specs/man/java.html |
| Sistema de módulos e loaders | https://openjdk.org/jeps/261 |
