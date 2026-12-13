# Benchmark comparativo justo

Para comparar tecnologias ou implementações (frameworks, linguagens, drivers, estratégias de acesso a dados).

## Paridade funcional primeiro

- Todas as implementações cumprem o **mesmo contrato**: rotas, payloads, status, códigos de erro, regras de negócio e controle de concorrência.
- A mesma suíte de cenários (por exemplo, BDD) passa em todas antes de medir. Implementação que faz menos trabalho não é "mais rápida".

## Equidade de ambiente

| Item | Regra |
| --- | --- |
| Infraestrutura | Mesmo banco, schema, índices, configuração e massa de dados |
| Recursos | Mesmo envelope de CPU e memória por contêiner, igual ao de produção |
| Configuração | Mesmos nomes de variáveis, mesmos tamanhos de pool e timeouts |
| Runtime | Flags equivalentes e documentadas (por exemplo, mesmo coletor de GC e proporção de heap) |
| Estado inicial | Base recarregada e aplicação reiniciada antes de cada execução |
| Rede | Mesmo caminho (mesmo proxy ou load balancer) para todas |

## Protocolo

1. Defina os critérios antes de medir (por exemplo, p95 abaixo do limite e erros abaixo de 1%).
2. Cenários: carga nominal, stress em degraus até a saturação, pico (spike) e duração longa (soak) quando a estabilidade importa.
3. Aquecimento descartado; repetições suficientes para ver a dispersão.
4. Registre por implementação: p50, p95, p99, throughput sustentado, taxa de erro, CPU, memória máxima e ponto de saturação.
5. Identifique o gargalo comum (por exemplo, CPU do contêiner ou pool de conexões) antes de atribuir diferença à tecnologia.

## Relato

- Tabela por cenário e degrau, com dispersão.
- Ressalvas: o que favorece cada implementação, configurações não exploradas, diferenças de maturidade.
- Conclusão restrita ao workload medido; não generalize.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Microbenchmark de JVM (quando o alvo é código, não serviço) | JMH: https://github.com/openjdk/jmh |
| Cenários de carga | `k6-load-testing.md` desta Skill e https://grafana.com/docs/k6/latest/ |
| Limites de CPU e memória do contêiner | https://docs.docker.com/engine/containers/resource_constraints/ |
