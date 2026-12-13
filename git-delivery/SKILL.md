---
name: git-delivery
description: >-
  Independente de stack. Conduz a entrega Git de uma mudança: checklist pré-PR com veredito GO/NO-GO,
  commits pequenos em Conventional Commits, descrição de Pull Request com evidências
  e operações Git de apoio (conflitos, cherry-pick, bisect, recuperação). Use ao
  pedir mensagem de commit, commitar, abrir ou atualizar um PR, ou perguntar
  "posso abrir o PR?". Não use para revisar o código em si.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Git Delivery

## Objetivo

Publicar mudanças de forma segura e rastreável. Gerar textos (mensagem de commit, descrição de PR) é sempre permitido; **executar** commit, push, abertura de PR, merge ou reescrita de histórico exige autorização explícita, e cada uma é uma autorização distinta.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Regras Git do projeto (`AGENTS.md`, `CONTRIBUTING.md`, hooks, commitlint) | Use as regras desta Skill |
| Branch base | Descubra a padrão (`git symbolic-ref refs/remotes/origin/HEAD`); não presuma `main` |
| Resultado da verificação | Sem evidência de testes e gates executados (PASS), o veredito é NO-GO |
| Template de PR do projeto (`.github/pull_request_template.md`) | Use `templates/pr-description.md` |

## Fluxo de execução

### 1. Checklist pré-PR (GO/NO-GO)

| Item | NO-GO quando |
| --- | --- |
| Branch | Commit direto em branch protegida (`main`, `master`, `develop` ou as definidas pelo projeto) |
| Escopo do diff (`git diff <base>...HEAD --stat`) | Arquivos inesperados ou mudanças independentes misturadas |
| Verificação | Testes ou gates obrigatórios em FAIL, SKIP ou NOT RUN sem justificativa aceita |
| Regressão | Correção de bug sem teste de regressão |
| Segredos | Credencial no diff (use o scanner do projeto, se houver; senão, busca por padrões como `password`, `token`, `secret`, `api_key`, `BEGIN PRIVATE KEY`) |
| Contrato público | Breaking change não versionado nem documentado |
| Documentação | Comportamento novo sem documentação impactada atualizada |
| Code review | Achado Critical ou High da revisão do diff sem plano |
| Higiene | `git diff --check` com erro; artefatos de build ou IDE preparados |

### 2. Commit (com autorização)

1. Confirme a branch; se protegida, crie uma conforme a convenção do projeto (por exemplo, `feature/*`, `fix/*`).
2. Revise `git status`, `git diff` e `git diff --cached`.
3. Agrupe por objetivo: mudanças independentes viram commits separados.
4. Prepare os arquivos **pelo caminho**, nunca `git add -A` às cegas.
5. Mensagem em Conventional Commits: `<tipo>(<escopo>): <descrição>`, tipos `feat`, `fix`, `perf`, `refactor`, `test`, `docs`, `style`, `build`, `ci`, `chore`, `revert`; descrição no imperativo ou presente, minúscula, sem ponto final, até 72 caracteres; corpo explica o porquê; breaking change com `!` e rodapé `BREAKING CHANGE:`. Siga o idioma e as regras do projeto (commitlint, CONTRIBUTING). Especificação: https://www.conventionalcommits.org/.
6. Deixe os hooks rodarem. Nunca use `--no-verify`.

### 3. Pull Request (com autorização)

1. Revise os commits (`git log <base>..HEAD --oneline`) e o diff completo.
2. PR com mais de ~500 linhas alteradas ou ~10 arquivos de áreas diferentes: proponha dividir antes de abrir (limiar de convenção; o princípio de mudanças pequenas vem das práticas de revisão do Google).
3. Preencha o template do projeto ou `templates/pr-description.md`, com verificações reais e resultados.

### 4. Operações de apoio

Conflitos, cherry-pick, bisect, recuperação de trabalho e limpeza de branches: `references/git-operations.md`.

## Regras de decisão

- **Coautoria e atribuição:** siga a regra do projeto. Há projetos que proíbem `Co-Authored-By` (o hook rejeita) e clientes de agente que pedem atribuição. Se as duas regras conflitarem, a do projeto prevalece; informe o conflito.
- Commits já publicados: prefira `revert` a `reset`.
- Idioma da mensagem de commit e da descrição do PR: o do projeto. Sem regra escrita, siga o idioma dominante nos commits e PRs recentes (`git log -20 --format=%s`); repositório novo, pergunte.

## Restrições

Sem autorização explícita, é proibido: push, merge, force-push, `reset --hard`, rebase de histórico publicado, excluir branch, `--no-verify`. Nunca coloque segredos em mensagens ou descrições; ao reportar um segredo encontrado, mostre só `arquivo:linha` mascarado.

## Tratamento de erros

| Situação | Comportamento |
| --- | --- |
| Hook rejeita o commit | Leia a mensagem do hook, corrija a causa e crie um commit novo (não use `--amend` num commit que não foi criado) |
| Push rejeitado (non-fast-forward) | Pare e informe; não force |
| Conflito | Siga `references/git-operations.md`; nunca descarte mudanças sem confirmar |

## Contrato de saída

- Checklist: tabela de itens com estado e **Veredito: GO | NO-GO**, com a justificativa de cada item bloqueante.
- Commit: mensagem proposta ou commit criado (hash e mensagem).
- PR: descrição pronta ou link do PR criado.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/git-operations.md` | Conflitos, cherry-pick, bisect, recuperação, limpeza de branches |
| `templates/pr-description.md` | Descrever um PR sem template no projeto |
