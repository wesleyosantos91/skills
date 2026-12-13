---
name: tech-debt-assessment
description: >-
  Independente de stack. Identifica, classifica e prioriza débito técnico num
  módulo ou projeto com evidência (arquivo e linha, métricas, incidentes):
  marcadores TODO e FIXME, duplicação, dependências desatualizadas, testes ausentes
  em código crítico, configuração fixa no código, complexidade e acoplamento,
  produzindo backlog priorizado por risco e custo. Use quando pedirem avaliação de
  débito técnico ou plano de melhoria. Não use para corrigir os itens sem
  autorização.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Tech Debt Assessment

## Objetivo

Transformar a sensação de "código ruim" num backlog priorizado e justificável, com custo de manter o débito e custo de pagá-lo.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Escopo (módulo, serviço, projeto) | Pergunte; sem resposta, comece pelo módulo mais alterado no histórico Git |
| Relatórios existentes (cobertura, análise estática, dependências, incidentes) | Gere o que for possível localmente ou registre como não disponível |

## Fluxo de execução

1. **Varredura** (comandos em `references/debt-signals.md`):
   - marcadores `TODO`, `FIXME`, `HACK`, `XXX` (com idade pelo `git blame`);
   - duplicação de regra de negócio;
   - dependências desatualizadas, sem manutenção ou com vulnerabilidade conhecida;
   - código crítico sem teste (cruze cobertura com áreas críticas);
   - configuração e segredos fixos no código;
   - complexidade e acoplamento (métodos longos, classes que mudam junto com tudo);
   - pontos de alteração frequente com defeitos (`git log` por arquivo cruzado com correções).
2. **Classificação** por prioridade:

| Prioridade | Critério |
| --- | --- |
| P0 — Risco de produção | Pode causar incidente ou vulnerabilidade se não for tratado |
| P1 — Bloqueia evolução | Impede ou encarece mudanças planejadas |
| P2 — Custo operacional | Aumenta tempo de depuração, onboarding ou manutenção |
| P3 — Melhoria | Sem impacto imediato |

3. **Esforço:** pequeno, médio ou grande, com a premissa da estimativa.
4. **Recomendação:** o que atacar primeiro e por quê (risco × frequência de alteração × esforço), e o que aceitar conscientemente.

## Regras de decisão

- Item sem evidência (arquivo e linha, métrica, incidente) não entra.
- Código estável (quase não muda e não falha) raramente merece prioridade, mesmo que seja feio.
- Débito aceito é registrado com motivo e data de revisão.

## Restrições

- Somente leitura: não corrija itens durante a avaliação.
- Não estime esforço como certeza; declare a premissa.

## Contrato de saída

| # | Prioridade | Local | Descrição | Evidência | Esforço | Recomendação |
| --- | --- | --- | --- | --- | --- | --- |

Mais: os três primeiros itens a atacar com justificativa e os itens aceitos conscientemente.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/debt-signals.md` | Coletar hotspots, acoplamento, idade de marcadores e vulnerabilidades com comandos reproduzíveis |
