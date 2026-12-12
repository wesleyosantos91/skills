# Avaliação da Skill `<skill-name>`

## Identificação

| Campo | Valor |
| --- | --- |
| Skill | `<skill-name>` |
| Origem | <repositório · branch · commit · caminho> |
| Versão | <metadata.version ou "não declarada"> |
| Autor | <metadata.author ou "não declarado"> |
| Ownership | <responsável existente ou "a definir" — nunca inventar> |
| Data da avaliação | <AAAA-MM-DD> |
| Avaliador | <agente e modelo, ou pessoa> |

## Diagnóstico estrutural

Árvore atual:

```text
<saída da árvore>
```

Árvore desejada (só componentes da allowlist):

```text
<árvore proposta>
```

Saída do validador: `python scripts/validate_structure.py <caminho>` → exit <código>

| Código | Severidade | Local | Mensagem |
| --- | --- | --- | --- |
| <código> | <erro/alerta> | <arquivo:linha> | <mensagem> |

## Quality Gates

| Gate | Status | Evidência |
| --- | --- | --- |
| 1 Structural Compliance | PASS/FAIL | <validador> |
| 2 Language Compliance | PASS/FAIL/NOT VERIFIED | |
| 3 Instruction Quality | | |
| 4 Context Efficiency | | |
| 5 Reliability | | |
| 6 Security | | |
| 7 Production Readiness | | |

## Quality Score

| Dimensão | Peso | Nota | Status | Evidência (arquivo:linha) | Problema | Melhoria |
| --- | ---: | ---: | --- | --- | --- | --- |
| Single Responsibility | 10 | | | | | |
| Discoverability | 10 | | | | | |
| Instruction Quality | 10 | | | | | |
| Determinism | 10 | | | | | |
| Reliability | 15 | | | | | |
| Context Efficiency | 10 | | | | | |
| Security | 10 | | | | | |
| Testability | 15 | | | | | |
| Maintainability | 5 | | | | | |
| Portability | 5 | | | | | |

Resultado de `scripts/quality_score.py`: <score ou faixa> · cobertura <x>% · <classificação>

Evidências faltantes e testes necessários: <lista>

## Maturidade

Nível: <Non-compliant | L1–L5>. Justificativa: <critério do próximo nível que falta comprovar>.

## Revisão de atualidade (online)

| Afirmação | Arquivo:linha | Estado (OK / DEPRECATED / REMOVED / CHANGED / CONTEXT-ERROR / NOT_VERIFIED) | Fonte oficial | Consultado em |
| --- | --- | --- | --- | --- |

## Findings

| # | Severidade | Finding | Evidência | Impacto | Recomendação |
| --- | --- | --- | --- | --- | --- |
| 1 | Critical/High/Medium/Low | | | | |

## Métricas de contexto

| Métrica | Valor | Observação |
| --- | --- | --- |
| Description | <n> caracteres | Custo em toda sessão |
| SKILL.md | <n> linhas, ~<n> tokens (estimativa bytes/4) | |
| Referências carregadas por ativação | <n> | |

## Proposta de evolução

1. <Ação, prioridade, esforço, critério de conclusão>

## Pendências e decisões

- <Decisão que depende do usuário>
