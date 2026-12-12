# Evidências — <título da entrega>

> <Se for evidência de uma etapa anterior: "Evidência histórica de AAAA-MM-DD, revisão <sha>. A validação atual está em <link>.">

## Contexto

| Campo | Valor |
| --- | --- |
| Data da execução | <AAAA-MM-DD> |
| Revisão avaliada | <branch · commit ou "working tree não commitada"> |
| Ambiente | <SO, arquitetura, runtime e versões (Java, Node, Python), build tool, Docker, bancos, brokers> |
| Escopo | <o que foi alterado e o que ficou explicitamente de fora> |

## Execução

| Comando ou verificação | Exit | Estado | Resultado observado |
| --- | ---: | --- | --- |
| `<comando exato>` | <0/1/…> | PASS/FAIL/SKIP/NOT RUN | <testes executados, falhas, ignorados, duração> |
| `git diff --check` | | | |

Resultado agregado: <PASS | PARCIAL | FAIL>, porque <motivo>.

## Critérios de aceitação

| Critério | Evidência (teste, cenário, saída) | Estado |
| --- | --- | --- |
| <critério 1> | <arquivo de teste / cenário / log> | PASS/FAIL/NOT RUN |

## Qualidade

| Gate | Meta do projeto | Medido | Estado | Fonte |
| --- | --- | --- | --- | --- |
| Cobertura de linhas | <meta> | <valor do relatório> | | <caminho do relatório> |
| Mutation score | <meta> | | | |
| Regras de arquitetura | Nenhuma violação | | | |

## Preservação

Arquivos ou contratos que **não** deveriam mudar e como isso foi confirmado (por exemplo, SHA-256 antes e depois, `git diff --stat` restrito):

| Artefato | Método | Resultado |
| --- | --- | --- |
| <contrato público, schema, migração anterior> | <SHA-256 / diff> | <inalterado> |

## Não executado e limitações

| Item | Estado | Motivo | Impacto | Como executar |
| --- | --- | --- | --- | --- |
| <verificação> | NOT RUN/SKIP | | | |

## Histórico de falhas

| Data | Verificação | Falha | Causa | Correção | Reexecução |
| --- | --- | --- | --- | --- | --- |

## Pendências e decisões humanas

- <pendência, responsável, condição>
