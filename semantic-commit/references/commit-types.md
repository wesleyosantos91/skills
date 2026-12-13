# Tipos de commit

| Tipo | Quando | Efeito em versão (ver nota abaixo) |
| --- | --- | --- |
| `feat` | Nova funcionalidade visível para quem usa o sistema | minor |
| `fix` | Correção de defeito | patch |
| `perf` | Melhora de desempenho sem mudar comportamento | patch (convenção de ferramenta) |
| `refactor` | Reestrutura código sem mudar comportamento nem corrigir defeito | — |
| `test` | Só testes (novos ou corrigidos) | — |
| `docs` | Só documentação | — |
| `style` | Formatação, sem mudança de lógica | — |
| `build` | Build, dependências, plugins, configuração de Quality Gates | — |
| `ci` | Pipeline de CI/CD | — |
| `chore` | Manutenção que não se encaixa acima e não afeta código de produção | — |
| `revert` | Reverte um commit anterior | patch no semantic-release (convenção de ferramenta) |

Qualquer tipo com `!` ou rodapé `BREAKING CHANGE:` indica versão major.

**Nota sobre versão:** a especificação só define o efeito de `feat` (MINOR), `fix` (PATCH) e breaking change (MAJOR); os outros tipos "não têm efeito implícito". `perf` e `revert` como patch são regras padrão do `@semantic-release/commit-analyzer`, não da especificação. Confira a configuração da ferramenta de release do projeto.

## Norma × convenção desta Skill

| Regra | Origem |
| --- | --- |
| `<tipo>[(escopo)][!]: <descrição>`, dois-pontos e espaço obrigatórios | Especificação (MUST) |
| Corpo e rodapés separados por uma linha em branco | Especificação (MUST) |
| Token de rodapé com `-` no lugar de espaço (`Reviewed-by`), separador `: ` ou ` #` | Especificação (MUST) |
| `BREAKING CHANGE` em maiúsculas; `BREAKING-CHANGE` é sinônimo | Especificação (MUST) |
| Com `!`, o rodapé `BREAKING CHANGE:` pode ser omitido | Especificação (MAY) |
| Tipos e escopo não diferenciam maiúsculas | Especificação (para implementadores) |
| Tipo em minúsculas, rodapé `BREAKING CHANGE:` também com `!`, cabeçalho até 72 caracteres, português | Convenção desta Skill, imposta pelo `check_commit_msg.py` (o padrão do commitlint é 100 caracteres) |

## Desempate

- Corrigiu defeito **e** refatorou: separe em dois commits; se não for possível, `fix`.
- Atualizou dependência para corrigir vulnerabilidade: `fix(deps)` se o defeito afeta o produto; senão `build(deps)`.
- Teste novo junto da funcionalidade: o tipo da funcionalidade (`feat`), não `test`.
- Alterou documentação gerada pelo código (OpenAPI): o tipo da mudança de código.

## Exemplos

```text
feat(pedidos): adiciona cancelamento parcial de itens
fix(auth): impede reutilização de token de atualização revogado
perf(relatorios): reduz consultas N+1 na listagem de faturas
refactor(estoque): extrai cálculo de reserva para ReservaService
test(pagamentos): cobre estorno após captura parcial
build(maven): configura JaCoCo e PIT com metas de 90%
ci: armazena em cache as dependências do Maven
docs(adr): registra decisão de usar Outbox transacional
revert: reverte "feat(pedidos): adiciona cancelamento parcial de itens"
```

Com corpo e breaking change:

```text
feat(api)!: retorna preço do produto como texto decimal

O tipo numérico causava arredondamento em ponto flutuante nos
clientes JavaScript.

BREAKING CHANGE: o campo `price` passa de número para string.
Clientes devem convertê-lo como decimal.
Refs: #142
```

## Contraexemplos

| Mensagem | Problema | Correção |
| --- | --- | --- |
| `feat: add order cancel` | Descrição em inglês | `feat(pedidos): adiciona cancelamento de pedido` |
| `fix: Corrigido o bug.` | Particípio, maiúscula, ponto final, vago | `fix(checkout): corrige total com cupom expirado` |
| `update stuff` | Sem tipo, inglês, vago | `chore: atualiza configuração do editor` |
| `feat(pedidos): adiciona cancelamento e corrige frete` | Duas mudanças | Dois commits: `feat` e `fix` |

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Especificação dos tipos, escopo, `!` e `BREAKING CHANGE` | Conventional Commits 1.0.0: https://www.conventionalcommits.org/en/v1.0.0/ |
| Relação com versões (MAJOR, MINOR, PATCH) | Semantic Versioning: https://semver.org/ |
| Trailers | https://git-scm.com/docs/git-interpret-trailers |
| Regras padrão do commitlint | https://github.com/conventional-changelog/commitlint/tree/master/%40commitlint/config-conventional |
| Regras de release do semantic-release | https://github.com/semantic-release/commit-analyzer |
