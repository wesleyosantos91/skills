---
name: semantic-commit
description: >-
  Independente de stack. Escreve, valida e explica mensagens de commit semântico
  (Conventional Commits) com descrição, corpo e rodapé sempre em português do
  Brasil; tipo e escopo seguem os tokens da especificação. Use sempre que for
  commitar ou o pedido for "commite", "faz o commit" ou "commita isso"; ao criar,
  sugerir, revisar, validar, encurtar, traduzir ou corrigir mensagem de commit;
  ao escolher o tipo (feat, fix, perf, refactor, chore, build, ci, docs, test),
  o escopo ou breaking change, mesmo quando a palavra "commit" não aparece; ao
  explicar a convenção de commits; ou ao dividir mudanças em commits. Não use
  para abrir Pull Request, operar branches nem configurar ferramentas como
  husky, commitlint ou semantic-release.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Semantic Commit

## Objetivo

Produzir mensagens de commit no padrão Conventional Commits, com o texto **sempre em português do Brasil**, legíveis no histórico e utilizáveis por ferramentas de changelog e versionamento semântico.

## Formato

```text
<tipo>(<escopo>)<!>: <descrição em português>

<corpo em português: o porquê da mudança>

<rodapé: BREAKING CHANGE: ..., Refs: ..., trailers>
```

- `tipo`: token da especificação, em inglês e minúsculo (tabela em `references/commit-types.md`).
- `escopo`: opcional, minúsculo, nome da área ou módulo como aparece no código (`pedidos`, `auth`, `maven`).
- `descrição`: português, verbo no presente do indicativo, 3ª pessoa ("adiciona", "corrige", "remove"): completa a frase "este commit…". Minúscula no início, sem ponto final, até 72 caracteres na primeira linha inteira.
- `corpo`: português, explica o motivo e o efeito, não repete o diff; linhas de até 72 colunas.
- `rodapé`: os tokens `BREAKING CHANGE`, `Refs`, `Closes` e trailers (`Co-Authored-By`, `Signed-off-by`) ficam como na especificação; o texto explicativo vai em português.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Mudanças staged (`git diff --staged`) ou descrição da mudança | Leia o diff; sem diff nem descrição, pergunte |
| Convenção do projeto (commitlint, CONTRIBUTING, hook `commit-msg`) | Use as regras desta Skill |
| Regra de coautoria do projeto | Siga a do cliente ou ferramenta em uso; se houver conflito, relate |

Se o projeto exigir explicitamente outro idioma ou formato, siga o projeto e informe a divergência desta Skill.

## Fluxo de execução

1. Leia o diff staged. Se ele contém mais de uma mudança lógica, proponha a divisão em commits (com os arquivos de cada um) antes de escrever mensagens.
2. Escolha o tipo pelo efeito observável, não pelos arquivos tocados (regras em `references/commit-types.md`).
3. Defina o escopo se a área for clara; omita se a mudança for transversal.
4. Escreva a descrição em português, com o verbo no presente.
5. Acrescente corpo quando o porquê não é óbvio, e rodapé para breaking change ou referência a issue.
6. Valide com `scripts/check_commit_msg.py` e corrija o que falhar.
7. Só execute `git commit` com autorização do usuário; caso contrário, entregue a mensagem.

## Regras de decisão

- Breaking change: `!` após tipo ou escopo **e** rodapé `BREAKING CHANGE:` com a incompatibilidade e a migração.
- Uma mudança lógica por commit; teste junto do código que ele cobre.
- Mudança em limites de Quality Gates ou CI vai em commit próprio (`build` ou `ci`) com a justificativa no corpo.
- Identificadores de código, nomes de classes, comandos e siglas não são traduzidos (`corrige NPE em PedidoService`).

## Restrições

- Nunca descrição em inglês, nem misturar idiomas na mesma frase, exceto identificadores.
- Nunca segredos, tokens, dados pessoais ou de clientes na mensagem.
- Não use `--no-verify` para contornar o hook de mensagem.
- Não reescreva mensagens de commits já publicados sem autorização (reescrever histórico afeta outras pessoas).

## Validação

```bash
python scripts/check_commit_msg.py --file .git/COMMIT_EDITMSG
python scripts/check_commit_msg.py --message "feat(pedidos): adiciona cancelamento parcial"
```

Saída: `OK` ou a lista de erros (código e motivo); exit 0 válido, 1 inválido, 2 uso incorreto. A checagem de idioma é heurística (detecta verbos e palavras comuns em inglês); a revisão final da redação é sua.

## Contrato de saída

A mensagem pronta em bloco `text`, o resultado da validação e, se houve divisão, a lista de commits com os arquivos de cada um. Se o commit foi criado: hash curto e primeira linha.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/commit-types.md` | Escolher tipo, decidir entre tipos parecidos, ver exemplos |
| `scripts/check_commit_msg.py` | Validar a mensagem antes do commit ou num hook `commit-msg` |
