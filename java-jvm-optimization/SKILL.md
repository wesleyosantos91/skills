---
name: java-jvm-optimization
description: >-
  Exclusiva para Java (JDK 8 a 25, HotSpot). Otimiza o runtime com evidência:
  escolha de coletor (Serial, Parallel, G1, ZGC, Shenandoah), dimensionamento de
  heap e memória nativa em container (ECS Fargate, EKS, Kubernetes, cgroups),
  flags da JVM, JIT, startup (CDS, AOT cache, Spring AOT, Native Image) e custo
  por requisição. Use para reduzir CPU, memória, latência, startup ou custo de uma
  aplicação Java, ou revisar flags e limites de container. Não use para investigar
  incidente em andamento nem para explicar internals sem decisão.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# JVM Optimization

## Objetivo

Melhorar CPU, memória, latência, throughput, startup ou custo de uma aplicação Java **sem mudar seu comportamento funcional**, uma variável por vez, sempre comparando com um baseline medido.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Objetivo e SLO (por exemplo, p99, throughput, custo) | Pergunte; sem objetivo, entregue só o diagnóstico do estado atual |
| Versão e distribuição do JDK, flags efetivas | `java -version` e `jcmd <pid> VM.flags`, ou `-XX:+PrintFlagsFinal`; sem isso, não proponha flags |
| Limites de CPU e memória do container e plataforma (ECS, Fargate, EKS, arquitetura) | Pergunte ou leia a task definition ou o manifest |
| Métricas atuais (GC, CPU, RSS, latência, throttling) | Colete antes; sem dados, não há otimização, só hipótese |
| Autorização para mudar ambiente | Sem autorização, entregue a proposta e o experimento, sem aplicar |

## Fluxo de execução

1. **Baseline:** JDK, distribuição, flags, coletor, heap, memória nativa, CPU, limites do container, workload, throughput, latência por percentil, taxa de erro e custo.
2. **Gargalo:** classifique o limitante (CPU, memória, GC, concorrência, locks, I/O, banco, rede, dependência externa, infraestrutura, configuração da aplicação). Se não for a JVM, diga isso e pare de ajustar a JVM.
3. **Hipótese** por mudança, com: problema, evidência, alteração, ganho esperado, risco, trade-off, validação e rollback.
4. **Experimento:** uma variável por vez, mesmas condições, várias repetições, aquecimento descartado.
5. **Validação:** compare com o baseline; reprove o que violar SLO, contrato, segurança, estabilidade ou integridade de dados.
6. **Custo:** quando aplicável, custo por milhão de requisições ou eventos com preço oficial da região e data (`references/finops.md`).
7. **Relatório:** baseline, hipóteses, evidências, mudanças, resultados com dispersão, ganhos, regressões, custos, riscos, recomendação e rollback.

## Regras de decisão

- **Defaults ergonômicos primeiro.** Só mude flag com evidência de que o padrão é o problema; nunca aplique lista genérica de flags.
- **Coletor por evidência**, não por reputação: nenhum coletor é superior em todo workload (`references/gc-selection.md`).
- **Container ≠ heap:** orçamento de memória = heap + metaspace + code cache + stacks + buffers diretos + nativa + agentes e sidecars (`references/container-memory.md`). Não há percentual universal de heap.
- `OutOfMemoryError` da JVM e OOM kill do container são problemas diferentes, com evidências diferentes.
- Flag exige coletor e versão compatíveis: confira na tabela de flags e na máquina (`-XX:+PrintFlagsFinal`). Flag removida ou obsoleta (por exemplo, `-XX:+ZGenerational` a partir do JDK 24) é bloqueio de upgrade.
- Flags experimentais, diagnósticas ou internas do JIT só com evidência e autorização explícita.
- Aumentar CPU ou memória é hipótese a validar (inclusive custo), não correção automática.
- Native Image e migração de runtime são decisões arquiteturais: avalie, não migre automaticamente.

## Restrições

- Não altere produção sem autorização; não invente resultados nem preços.
- Não confunda tuning de aplicação (consultas, pools, alocação) com tuning de runtime: registre qual é qual.
- Não estabeleça metas universais de p99, CPU ou memória.

## Contrato de saída

Tabela por mudança proposta ou testada: problema, evidência, alteração, ganho esperado, resultado medido (com dispersão), risco, trade-off, validação e rollback. Mais: baseline, conclusão restrita ao workload medido e pendências.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/gc-selection.md` | Escolher ou trocar coletor; interpretar sintomas de GC |
| `references/jvm-flags.md` | Avaliar ou propor qualquer flag da JVM |
| `references/container-memory.md` | Dimensionar memória e CPU em Docker, ECS Fargate, EKS ou Kubernetes; cenários de Fargate |
| `references/startup-and-jit.md` | Startup, warm-up, JIT, CDS, AOT cache, Spring AOT, Quarkus, CRaC, Native Image |
| `references/workloads.md` | Otimizar REST síncrona ou reativa, consumidores Kafka ou SQS, batch, CPU-bound, I/O-bound, DynamoDB, PostgreSQL |
| `references/finops.md` | Calcular custo por requisição ou evento e densidade |
