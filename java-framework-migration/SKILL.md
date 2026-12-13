---
name: java-framework-migration
description: >-
  Exclusiva para Java. Avalia primeiro se vale a pena e depois planeja a troca de
  framework entre Spring Boot, Quarkus e Jakarta EE em qualquer direção (Spring
  → Quarkus, Quarkus → Spring, Jakarta EE → Spring, Jakarta EE → Quarkus e o
  inverso): custo, risco, ganho medido, mapeamento de injeção, REST,
  persistência, configuração, segurança, mensageria e testes, e estratégia
  incremental. Use ao considerar ou executar troca de framework Java. Não use
  para upgrade de versão dentro do mesmo framework.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Java Framework Migration

## Objetivo

Decidir com evidência se a troca de framework compensa e, se compensar, executá-la de forma incremental, com paridade funcional comprovada e rollback possível em cada etapa.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Motivação (startup, memória, custo, padronização, suporte, conhecimento do time) e meta mensurável | Pergunte; sem meta, a recomendação padrão é não migrar |
| Framework e versão de origem e destino; JDK | Leia o build |
| Tamanho e criticidade do sistema; cobertura de testes; integrações | Levante do código e do time |
| Restrições (prazo, time, plataforma, suporte comercial) | Pergunte |
| Autorização para executar | Sem autorização, entregue só a análise de viabilidade |

## Fluxo de execução

1. **Vale a pena?** Preencha a análise de viabilidade (`references/decision.md`): problema real, alternativas sem migrar, ganho **medido** em protótipo, custo, risco e reversibilidade. Recomende migrar, não migrar ou migrar parcialmente.
2. **Prova de conceito:** um serviço ou fatia representativa no destino, com o mesmo contrato, comparado com o original (desempenho, memória, startup, custo).
3. **Mapeamento:** cada recurso da origem para o equivalente no destino (`references/mapping.md`), com lacunas explícitas.
4. **Estratégia incremental:** por serviço ou por fatia (strangler), com camada de compatibilidade quando existir (extensões Spring do Quarkus), nunca big bang em sistema crítico.
5. **Paridade:** testes de contrato e integração passam nos dois lados; métricas, logs e traces equivalentes.
6. **Corte e rollback:** tráfego migrado aos poucos, com volta possível.

## Regras de decisão

- Migração sem meta mensurável ou sem ganho demonstrado em protótipo: recomende não migrar.
- Antes de trocar o framework, avalie alternativas mais baratas: upgrade de versão, AOT cache, ajuste de JVM ou de container, native image no framework atual.
- Camada de compatibilidade (por exemplo, extensões Spring do Quarkus) cobre só um subconjunto de APIs: confira a lista suportada; não é migração completa.
- Comparação entre frameworks só com paridade funcional e mesma versão de JDK.

## Restrições

- Não inicie migração sem aprovação explícita da análise de viabilidade.
- Não altere produção nem branches sem autorização; não declare paridade sem testes nos dois lados.

## Contrato de saída

Análise de viabilidade com recomendação; se aprovada, mapeamento com lacunas, plano incremental com critérios de paridade, validação e rollback por etapa, e riscos.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/decision.md` | Decidir se a migração compensa; matriz de critérios |
| `references/mapping.md` | Mapear recursos entre Spring Boot, Quarkus e Jakarta EE em qualquer direção |
