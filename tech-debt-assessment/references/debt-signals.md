# Sinais de débito e como coletá-los

Comandos somente leitura; rode na raiz do repositório.

| Sinal | Comando ou fonte | Leitura |
| --- | --- | --- |
| Arquivos mais alterados (hotspots) | `git log --since=12.months --format= --name-only \| sort \| uniq -c \| sort -rn \| head -20` | Alteração frequente × complexidade = prioridade |
| Arquivos com mais correções | `git log --since=12.months -i --grep='^fix' --format= --name-only \| sort \| uniq -c \| sort -rn \| head` | Depende de mensagens no padrão Conventional Commits; senão, cruze com issues |
| Arquivos que mudam juntos (acoplamento) | `git log --format='--%h' --name-only` agrupado por commit | Pares frequentes em módulos diferentes indicam fronteira errada |
| Idade de marcadores | `git grep -n -E 'TODO\|FIXME\|HACK\|XXX'` e `git blame -L <linha>,<linha> --porcelain <arquivo>` | Marcador antigo é débito aceito sem registro |
| Vulnerabilidades em dependências | Scanner do projeto; base pública OSV ou GitHub Advisory Database | Severidade pela base; exploração real exige análise |
| Cobertura em código crítico | Relatório do projeto (JaCoCo, coverage.py, Istanbul) | Cruze com a lista de áreas críticas, não use a média |

## Classificação do débito (convenção, quadrante de Fowler)

| | Imprudente | Prudente |
| --- | --- | --- |
| **Deliberado** | "Não temos tempo para design" | "Entregamos agora e tratamos a consequência" |
| **Inadvertido** | "O que é camadas?" | "Agora sabemos como deveríamos ter feito" |

Use para decidir a ação: débito prudente e deliberado já deveria ter registro e data de revisão; débito imprudente indica lacuna de prática, não só de código.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Opções de `git log`, `git blame`, `git grep` | https://git-scm.com/docs |
| Vulnerabilidades conhecidas | https://osv.dev/ e https://github.com/advisories |
| Formato padrão de achados de análise estática | SARIF: https://docs.github.com/en/code-security/code-scanning/integrating-with-code-scanning/sarif-support-for-code-scanning |
| Quadrante de débito técnico | https://martinfowler.com/bliki/TechnicalDebtQuadrant.html |
