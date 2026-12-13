---
name: spec-driven-development
description: >-
  Independente de stack. Redige e revisa a especificação de uma feature como
  contrato verificável antes da implementação (requisitos atômicos, cenários BDD,
  requisitos não funcionais mensuráveis) e confronta especificação e código,
  bloqueando implementação com requisito ambíguo; aceita formatos como OpenSpec.
  Use quando uma demanda precisar virar especificação, ou para validar se código e
  spec estão alinhados. Não use para alterar especificação aprovada sem
  autorização nem para implementar código.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Spec-Driven Development

## Objetivo

Fazer da especificação o contrato da feature: código e testes derivam dela, não o contrário. O agente registra no máximo o estado **Proposta**; a aprovação é decisão humana verificável.

## Modos

| Modo | Quando | Saída |
| --- | --- | --- |
| `write` (padrão) | Demanda a especificar ou especificação a ajustar | Especificação no formato do projeto ou em `templates/spec.md` |
| `validate` | Antes de implementar, ou para conferir código contra a spec | Relatório GO/NO-GO por requisito |

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Requisitos de origem (PRD, issue, pedido) | Pergunte; requisito ausente vira pendência, não invenção |
| Template e catálogo de especificações do projeto | Use `templates/spec.md`; IDs sequenciais (`FEAT-0001`) |
| Ferramenta de especificação (OpenSpec, design doc) | Use o formato dela; os critérios de qualidade desta Skill continuam valendo |

## Fluxo de execução (modo `write`)

1. Confirme se já existe especificação relacionada e o próximo identificador.
2. Preencha o template sem remover seções; o indefinido fica como pendência.
3. Requisitos funcionais atômicos (`RF-01`) e rastreáveis à origem.
4. Cenários BDD (`Dado` / `Quando` / `Então`) observáveis, cobrindo sucesso, erro e limites; cada um comprovável por um teste automatizado identificável.
5. Requisitos não funcionais só com métrica ou critério verificável.
6. Documentação impactada e estratégia de testes, sem prometer ferramentas não configuradas.
7. Estado **Proposta** e pendências listadas.

## Fluxo de execução (modo `validate`)

1. Para cada requisito e cenário: está claro (dois leitores derivariam os mesmos testes)? Há teste que o prova? O código o implementa? Use o checklist de `references/spec-quality.md`.
2. Requisito ambíguo ou contraditório: **NO-GO** para implementar aquele item, com a pergunta que resolve.
3. Código sem requisito correspondente: escopo não autorizado, achado a relatar.

## Regras de decisão

- Sem detalhes de implementação além das restrições arquiteturais necessárias.
- Contradição com PRD ou ADR fica registrada como pendência, sem precedência automática.
- Especificação aprovada só muda por processo de mudança autorizado.

## Restrições

- Não marque a especificação como aprovada.
- Não implemente código a partir de especificação em estado Proposta.

## Contrato de saída

Modo `write`: a especificação e a lista de pendências. Modo `validate`: tabela requisito × clareza × teste × implementação, com veredito GO/NO-GO.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `templates/spec.md` | O projeto não tem template próprio |
| `references/spec-quality.md` | Modo `validate`, ou ao escrever cenários Gherkin executáveis |
