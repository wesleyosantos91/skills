---
name: java-jvm-internals
description: >-
  Exclusiva para Java (JDK 8 a 25, HotSpot). Explica com precisão como a JVM
  funciona: class loading, bytecode, interpretador, JIT (C1, C2, tiered, OSR,
  deoptimização, inlining, escape analysis), áreas de memória (heap por coletor,
  metaspace, code cache, stacks, memória nativa e direta), object headers, TLAB,
  safepoints, CDS e AOT cache, e o que mudou entre as versões LTS. Use para
  entender ou ensinar o comportamento do runtime, ou embasar uma decisão. Não use
  para ajustar flags, investigar incidente nem medir desempenho.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# JVM Internals

## Objetivo

Explicar o runtime Java de forma correta e verificável, separando o que a especificação da JVM exige do que é detalhe de implementação do HotSpot, e o que vale em cada versão LTS (8, 11, 17, 21, 25).

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Versão e distribuição do JDK em uso | Pergunte, ou leia `java -version`; sem isso, responda para o JDK 25 e diga que a resposta depende da versão |
| Coletor de lixo em uso | Leia `java -XX:+PrintFlagsFinal -version` (flags `Use*GC`) ou o log de GC; não presuma G1 |
| Pergunta ou decisão que motiva a explicação | Pergunte, para não entregar teoria sem uso |

## Fluxo de execução

1. Classifique a pergunta: execução (class loading, interpretação, JIT), memória, sincronização e safepoints, inicialização (CDS, AOT), ou diferenças entre versões.
2. Para cada afirmação, diga a origem: **JVMS/JLS** (vale para qualquer JVM conforme), **HotSpot** (implementação da OpenJDK) ou **distribuição** (por exemplo, coletor que só existe em alguns builds).
3. Carregue a referência do tema (tabela abaixo) e responda com o nível de detalhe pedido.
4. Quando a resposta depender da versão, mostre a diferença com a JEP que a introduziu.
5. Quando der para comprovar na máquina, mostre o comando de leitura (`java -XX:+PrintFlagsFinal -version`, `jcmd <pid> VM.flags`, `-Xlog:gc*`) em vez de afirmar de memória.

## Regras de decisão

- Organização geracional (eden, survivor, old) não é universal: depende do coletor. Serial, Parallel e G1 são geracionais; ZGC é geracional a partir do JDK 21 (opcional) e só geracional a partir do 24; Shenandoah tem modo geracional como produto no JDK 25. Epsilon não coleta.
- A JVMS não define coletor, gerações, C1/C2 nem code cache: isso é HotSpot. A JVMS define formato de class file, instruções, áreas de dados em tempo de execução de forma abstrata, e carga, ligação e inicialização de classes.
- Valores padrão (tamanho de heap, coletor escolhido) vêm da ergonomia e mudam com CPU e memória visíveis: confira na máquina, não declare valor fixo.
- Detalhe interno sem uso prático para a pergunta não entra na resposta.

## Restrições

- Não recomende flags nem mudanças de configuração: explicar o runtime não é ajustar o runtime.
- Não cite comportamento de versão posterior ao JDK 25 como se valesse no projeto.
- Não invente números (custo de safepoint, ganho de inlining); sem medição, descreva o mecanismo.

## Contrato de saída

Explicação em camadas (resumo em uma frase, mecanismo, consequência prática), com a origem de cada afirmação (JVMS, JLS, HotSpot, distribuição) e a versão em que vale. Quando houver comando que comprove, inclua-o.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/execution-and-jit.md` | Class loading, bytecode, interpretador, tiered compilation, OSR, deoptimização, inlining, escape analysis, safepoints |
| `references/memory-areas.md` | Heap por coletor, metaspace, code cache, stacks, memória direta e nativa, object headers, TLAB, memória reservada × comprometida × residente |
| `references/version-matrix.md` | Diferenças entre JDK 8, 11, 17, 21 e 25, com a JEP de cada mudança; CDS e AOT cache |
