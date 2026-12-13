---
name: performance-optimization
description: >-
  Independente de stack; referência para testes de carga com k6. Conduz
  engenharia de desempenho com medição antes e depois, protocolo reproduzível e
  trade-offs: latência p95/p99, throughput, CPU, memória, concorrência, pools,
  SQL, índices, N+1, cache, lotes e I/O, além de benchmark comparativo justo.
  Use quando houver problema ou requisito de desempenho, mudança em caminho
  quente ou decisão que dependa de desempenho. Não use para otimizar sem medição
  nem inventar metas; em Java, não use para runtime da JVM (GC, flags, JFR,
  virtual threads, CDS/AOT), microbenchmark JMH ou comparação entre frameworks.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Performance Optimization

## Princípios

- Medir antes de otimizar; sem baseline não há ganho a declarar.
- Nenhuma tecnologia é "mais rápida" sem o workload: depende de volume, concorrência, padrão de acesso e gargalo real.
- Meta absoluta (por exemplo, p95 < 300 ms) só quando definida pelo negócio ou por norma, com protocolo reproduzível.

## Modos

| Modo | Quando | Saída |
| --- | --- | --- |
| `optimize` (padrão) | Lentidão, requisito de desempenho, caminho quente | Baseline, diagnóstico, mudança, nova medição |
| `review` | Revisar diff com risco de desempenho | Achados com evidência ou "a medir" |
| `compare` | Escolher entre tecnologias ou implementações | Benchmark justo com `references/comparative-benchmark.md` |

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Pergunta e critério de sucesso | Pergunte; sem critério, entregue só diagnóstico |
| Ambiente representativo e dados de carga | Registre a diferença para produção como limitação |
| Ferramentas de carga e profiling do projeto | Use as existentes; criar infraestrutura de carga exige autorização |

## Fluxo de execução (modo `optimize`)

1. **Pergunta:** indicador (p95, p99, throughput, CPU, memória, alocação), cenário, workload e critério.
2. **Ambiente:** hardware ou limites do contêiner, SO, runtime e flags, versão da aplicação, banco e dados.
3. **Baseline:** com aquecimento e várias repetições; registre dispersão, não só a média.
4. **Diagnóstico:** profiling e planos de execução para achar o gargalo real (`references/diagnosis-checklist.md`).
5. **Uma variável por vez:** uma otimização por medição.
6. **Nova medição** nas mesmas condições.
7. **Trade-offs:** ganho versus complexidade, memória, legibilidade, operação e riscos de concorrência.
8. **Correção preservada:** suíte de testes completa depois da mudança.

## Regras de decisão

- Execução única não é evidência; repita e compare dispersões.
- Otimize o gargalo medido, não o suspeito.
- Teste de carga contra ambiente compartilhado ou produção só com autorização explícita.
- Cache só com estratégia de invalidação e medição de acerto.

## Restrições

- Não invente números nem extrapole de execuções únicas.
- Não declare melhoria sem medição antes e depois nas mesmas condições.

## Contrato de saída

Protocolo (pergunta, ambiente, workload, repetições, critério), baseline, diagnóstico com evidência, mudança, resultado com dispersão, trade-offs, comandos e localização dos dados brutos.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/diagnosis-checklist.md` | Procurar o gargalo (JVM, concorrência, banco, I/O) |
| `references/comparative-benchmark.md` | Modo `compare` |
| `references/k6-load-testing.md` | Escrever ou rodar testes de carga com k6 |
