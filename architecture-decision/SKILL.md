---
name: architecture-decision
description: >-
  Independente de stack; referências para Java/Spring. Conduz decisões técnicas
  fundamentadas (alternativas, critérios, trade-offs, reversibilidade,
  evidências) e as registra em ADR ou documento de system design, com diagramas
  C4 quando úteis. Use quando uma mudança exigir escolher tecnologia,
  padrão ou estrutura, contrariar um ADR, desenhar um sistema novo, definir a
  organização de pacotes e módulos de um projeto novo, desenhar diagramas de
  arquitetura (C4 de contexto, contêineres ou componentes) ou revisar uma
  arquitetura. Não use para checar conformidade com decisões já aceitas.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Architecture Decision

## Objetivo

Chegar a uma decisão contextual, justificada por requisitos e evidências, nunca por preferência tecnológica. O agente **propõe**; quem aceita é uma pessoa responsável. O agente nunca marca um ADR como aceito nem altera um ADR aceito: mudar uma decisão é registrar um novo ADR que substitui o anterior.

## Modos

| Modo | Pedido típico | Saída |
| --- | --- | --- |
| `decide` | "JPA ou JDBC?", "Kafka ou SQS?", mudança que contraria um ADR | Análise de decisão + ADR proposto |
| `design` | "Desenhe o sistema de X", RFC, sistema novo | `templates/system-design.md` preenchido |
| `review` | "Revise a arquitetura deste serviço" | Achados com severidade (`references/architecture-review-checklist.md`) |
| `diagram` | "Faça o C4 do sistema" | Diagramas conforme `references/c4-diagrams.md` |

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Mapa técnico do projeto | Leia build, módulos, configuração e ADRs existentes; a tecnologia já usada é sempre uma alternativa |
| Requisitos e metas não funcionais (latência, throughput, volume, disponibilidade) | Pergunte; sem resposta, marque cada número como hipótese |
| ADRs vigentes e seu template | Use `templates/adr.md` e numeração sequencial `ADR-NNNN` |
| Restrições (time, plataforma, licença, custo, operação) | Registre como não informadas |

## Fluxo de execução (modo `decide`)

1. **Pergunta de decisão:** uma frase com o que precisa ser decidido e por que agora.
2. **Critérios com peso**, derivados dos requisitos. Sempre inclua: aderência ao que o projeto usa, custo de migração, operação, segurança, testabilidade, manutenção, reversibilidade.
3. **Alternativas:** no mínimo "manter como está" e duas opções viáveis. Descarte o inviável com motivo.
4. **Avaliação:** cada alternativa contra cada critério, com evidência (documentação oficial com data da consulta, medição, PoC, histórico do projeto). Sem evidência, marque como **hipótese**.
5. **Reversibilidade:** decisão barata de desfazer admite experimento; decisão cara ou irreversível exige evidência mais forte e aprovação explícita.
6. **Evidência adicional:** se a decisão depende de desempenho ou de comportamento não documentado, proponha PoC ou benchmark com protocolo (pergunta, ambiente, carga, critério de aceite definido antes); meça no ambiente e volume representativos e compare com o mesmo protocolo para cada alternativa.
7. **Recomendação:** alternativa recomendada, riscos residuais, condições para revisitar e regras automatizadas que mudariam (por exemplo, uma regra de arquitetura que só entra depois do ADR aceito).
8. **Registro:** com autorização, redija o ADR com status **Proposta** (template do projeto ou `templates/adr.md`) e peça a aprovação.

## Regras de decisão

- Escolha local e reversível sem efeito fora de uma classe não precisa de ADR.
- Conflito com ADR aceito: pare e proponha novo ADR; não implemente com base em decisão não aceita.
- Uma decisão por ADR. Um documento de design pode gerar vários ADRs.
- Afirmações de versão ou suporte vêm da documentação oficial da versão exata, com data; nunca da memória.

## Restrições

- Não invente números de carga, SLO, custo ou datas; marque hipóteses.
- Não altere regras de arquitetura nem implemente a decisão neste fluxo.

## Contrato de saída

Modo `decide`: pergunta; critérios com peso; matriz alternativas × critérios com evidências; recomendação; alternativas rejeitadas e por quê; riscos; reversibilidade; evidência pendente; ADR proposto (ou o motivo para não haver ADR).

## Critérios de aceite

- A tecnologia existente foi avaliada como alternativa.
- Toda vantagem afirmada tem evidência ou está marcada como hipótese.
- Nenhum ADR foi marcado como aceito pelo agente.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/java-spring-persistence.md` | Decisão de acesso a dados relacionais (JDBC, Spring Data JDBC, JPA) |
| `references/java-spring-compatibility.md` | Decisão envolvendo versão de Java ou Spring Boot |
| `references/architecture-review-checklist.md` | Modo `review` |
| `references/c4-diagrams.md` | Modo `diagram`, ou diagrama num ADR ou design |
| `templates/adr.md` | Registrar decisão sem template no projeto |
| `templates/system-design.md` | Modo `design` |

## Exemplo

> Pergunta: como persistir o agregado `Pedido` (5 tabelas, lote de 10 mil itens por minuto)? Atual: Spring Data JPA. Alternativas: manter JPA com batch; Spring Data JDBC; JdbcClient com SQL explícito e UPSERT. Hipótese: JdbcClient reduz round-trips no lote, a provar com PoC no volume real. Recomendação provisória: JPA no CRUD e JdbcClient só no lote, com ADR proposto após a PoC.
