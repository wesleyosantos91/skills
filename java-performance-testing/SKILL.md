---
name: java-performance-testing
description: >-
  Exclusiva para Java (JDK 8 a 25). Comprova desempenho e eficiência de
  aplicações Java com metodologia reproduzível: microbenchmarks JMH corretos,
  layout de objetos com JOL, testes de carga, stress, spike e soak (k6, Gatling,
  JMeter), benchmarks de startup, warm-up, container e custo, e comparações
  controladas (versões do JDK, coletores, virtual threads, Spring Boot ×
  Quarkus, AMD64 × ARM64, AOT cache). Use para medir, comparar ou criar teste de
  desempenho Java. Não use para ajustar a JVM nem investigar incidente.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Java Performance Testing

## Objetivo

Produzir números confiáveis: o experimento mede o que diz medir, é reproduzível e controla tudo o que não está sendo comparado. Uma conclusão vale só para o workload e o ambiente medidos.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Pergunta e critério de aceite definidos antes de medir | Pergunte; sem critério, entregue só os números com dispersão |
| Nível do teste: micro (método), componente, integração, carga do serviço | Derive da pergunta; microbenchmark não responde pergunta de serviço |
| Ambiente controlado (JDK, distribuição, framework, CPU, memória, arquitetura, GC) | Registre o que houver e declare o que não foi controlado |
| Autorização para gerar carga em ambiente compartilhado | Sem autorização, só ambiente local ou isolado |

## Fluxo de execução

1. **Pergunta e hipótese:** o que se compara e qual diferença importaria.
2. **Escolha do nível e da ferramenta:** JMH para código isolado (`references/jmh.md`); k6, Gatling ou JMeter para o serviço (`references/load-and-system-tests.md`).
3. **Controle:** mesma versão de tudo, exceto a variável; dados e dependências equivalentes; recursos de container idênticos.
4. **Execução:** aquecimento descartado, várias execuções (forks no JMH, repetições na carga), duração suficiente para estabilizar.
5. **Coleta:** métricas da lista obrigatória aplicável, com percentis e dispersão; JFR ou profiler quando for explicar a diferença.
6. **Análise:** diferença maior que a variação entre execuções; explique a causa com profiler antes de atribuir à tecnologia.
7. **Relatório:** protocolo, ambiente, resultados por cenário, ressalvas e o que favorece cada lado.

## Regras de decisão

- Uma variável por comparação; comparar JDK 21 com 25 e trocar coletor ao mesmo tempo não diz qual mudança causou o efeito.
- Execução única não é evidência; resultado dentro da margem de erro é "sem diferença demonstrada".
- Gerador de carga não pode ser o gargalo; confira CPU do gerador e iterações descartadas.
- Latência: percentis (p50, p90, p95, p99, p99.9) com carga aberta (taxa de chegada), não média com carga fechada.
- Comparação de frameworks só com paridade funcional (mesmo contrato, mesmas regras, mesmo banco).
- Sem metas universais: o critério vem do SLO do projeto.

## Restrições

- Não invente resultados nem extrapole para outro hardware ou workload.
- Não gere carga contra produção ou ambiente compartilhado sem autorização explícita.
- Não monte comparação enviesada (configuração padrão de um lado, ajustada do outro).

## Contrato de saída

Protocolo (pergunta, hipótese, critério), ambiente completo, comandos, resultados por cenário com dispersão ou intervalo de erro, explicação da diferença com evidência de profiler, ressalvas e localização dos dados brutos.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/jmh.md` | Microbenchmark: anotações, modos, padrões, profilers e erros clássicos; JOL |
| `references/load-and-system-tests.md` | Carga, stress, spike, soak, startup, warm-up, consumidores Kafka e SQS, métricas obrigatórias |
| `references/comparisons.md` | Comparar versões do JDK, coletores, virtual threads, frameworks, arquiteturas, AOT cache e configurações de container |
