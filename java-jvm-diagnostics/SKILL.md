---
name: java-jvm-diagnostics
description: >-
  Exclusiva para Java (JDK 8 a 25). Investiga problemas de runtime e incidentes
  em aplicações Java: CPU alta, OutOfMemoryError (heap, metaspace, buffer direto,
  threads), OOM kill de container, vazamento de memória ou nativo, deadlock,
  esgotamento de pools, pinning de virtual threads, GC excessivo, throttling,
  regressão de latência ou startup e crash com hs_err. Usa jcmd, JFR, NMT,
  thread e heap dumps e async-profiler com classificação de impacto. Use quando
  algo já está errado. Não use para otimização preventiva sem sintoma.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# JVM Diagnostics

## Objetivo

Chegar à causa raiz de um problema de runtime Java com evidência, usando o procedimento de menor impacto que responda à pergunta, sem expor dados sensíveis nem alterar o ambiente sem autorização.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Sintoma, início, impacto e ambiente (local, homologação, produção) | Pergunte; sem ambiente identificado, nada intrusivo é executado |
| Versão e distribuição do JDK, imagem (JDK, JRE, distroless) | Leia `jcmd <pid> VM.version` ou o Dockerfile; ferramentas podem não existir na imagem |
| Métricas e logs disponíveis (APM, Prometheus, CloudWatch, logs de GC) | Liste o que existe; lacuna de sinal vira ação de instrumentação |
| Autorização para procedimentos de impacto moderado ou intrusivo | Sem autorização: só observação de baixo impacto |

## Fluxo de execução

1. **Sintoma e impacto:** o que, desde quando, quem é afetado, o que mudou (deploy, tráfego, dados, infraestrutura).
2. **Evidência de baixo impacto primeiro:** métricas, logs de aplicação e de GC, `VM.version`, `VM.flags`, métricas do container (CPU, throttling, memória, reinícios).
3. **Hipóteses** ordenadas por probabilidade, incluindo causas **fora da JVM**: banco, pools, DNS, TLS, rede, Kafka, SQS, DynamoDB, serviços externos, limites de infraestrutura.
4. **Correlação** de métricas no tempo (latência × GC × CPU × throttling × pool × dependência); correlação não prova causa.
5. **Confirmação** com a ferramenta de menor impacto que discrimina as hipóteses (`references/tool-safety.md`).
6. **Mitigação** proposta (com autorização para aplicar) e **correção definitiva**, separadas.
7. **Validação** de que o sintoma sumiu nas mesmas condições, e **prevenção**: alerta, métrica ou teste que pegaria a recorrência.

## Regras de decisão

- Classifique todo procedimento antes de executar: observação de baixo impacto, diagnóstico de impacto moderado, diagnóstico intrusivo, restrito ou destrutivo.
- Heap dump, histograma de classes ou procedimento intrusivo: só com autorização explícita, depois de identificar ambiente e processo, avaliar pausa e latência, checar espaço em disco, definir local seguro, retenção e descarte.
- `OutOfMemoryError` (da JVM) e OOM kill (do kernel) têm evidências diferentes: trate como hipóteses distintas (`references/memory-scenarios.md`).
- Aumentar heap não substitui investigar vazamento; `System.gc()` não é solução.
- Native Memory Tracking só funciona se a JVM foi iniciada com `-XX:NativeMemoryTracking=summary|detail`; sem isso, a resposta é "Native memory tracking is not enabled".

## Restrições

- Nunca envie heap dumps, thread dumps, gravações JFR ou logs com dados sensíveis a serviços externos sem autorização.
- Não reinicie processos ou containers automaticamente; não altere flags em produção sem autorização.
- Não declare causa raiz sem demonstração; use "causa provável" com o grau de confiança.

## Contrato de saída

Sintoma e impacto; linha do tempo; evidências com origem; hipóteses (confirmadas, descartadas, abertas); procedimentos executados com a classe de impacto e a autorização; causa raiz ou provável; mitigação; correção definitiva; validação; prevenção.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/tool-safety.md` | Escolher ferramenta e comando; conferir impacto, disponibilidade e permissão |
| `references/memory-scenarios.md` | Qualquer sintoma de memória: OOM de heap, metaspace, direto, threads, nativo, OOM kill |
| `references/cpu-threads-latency.md` | CPU alta, deadlock, pools esgotados, pinning, event loop bloqueado, throttling, regressões, crash |
| `references/jfr-and-profiling.md` | Gravar e analisar JFR, async-profiler, flame graphs e logs de GC |
