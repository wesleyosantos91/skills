# Operações Git de apoio

Antes de qualquer operação: confirme a branch atual (`git branch --show-current`) e o estado (`git status`). Explique o que o comando faz antes de executar. Operações que reescrevem ou descartam trabalho exigem confirmação.

## Resolver conflitos

1. `git diff --name-only --diff-filter=U` lista os arquivos em conflito.
2. Leia cada arquivo e entenda a intenção dos dois lados (ours e theirs), inclusive pelos commits de origem (`git log --merge`).
3. Proponha a resolução que preserva as duas intenções; quando forem incompatíveis, pergunte.
4. Rode os testes afetados antes de concluir o merge ou o rebase.
5. Nunca resolva descartando um lado sem confirmação.

## Organizar commits antes do PR

- `git log <base>..HEAD --oneline` para ver o histórico da branch.
- Proponha squash, reordenação ou reescrita das mensagens. Rebase interativo não está disponível em todos os ambientes de agente; use `git rebase` com `--autosquash` e commits `fixup!`, ou peça para a pessoa executar.
- Só em histórico **não publicado**, ou com autorização explícita.

## Cherry-pick

1. Identifique o commit (`git log --oneline --all -- <arquivo>`).
2. `git cherry-pick -x <sha>` (o `-x` registra a origem).
3. Em conflito, resolva como acima e `git cherry-pick --continue`.

## Bisect (achar o commit que introduziu um defeito)

1. Defina um commit bom e um ruim.
2. Com teste automatizável: `git bisect start <ruim> <bom>` e `git bisect run <comando-de-teste>`.
3. Sem teste automatizável, guie a pessoa marcando `good` e `bad`.
4. Ao terminar: `git bisect reset`.

## Recuperar trabalho

- `git reflog` encontra commits "perdidos" após reset ou rebase.
- `git stash list` e `git stash show -p stash@{n}` mostram trabalho guardado.
- `git log --all --graph --oneline` visualiza todas as branches.
- Recupere criando uma branch no commit encontrado (`git branch recover/<nome> <sha>`), sem resetar a branch atual.

## Limpar branches

- `git branch --merged <base>` lista branches já integradas.
- Sugira a lista para exclusão; exclua só após confirmação, nunca a branch base nem branches remotas sem autorização.

## Vincular issue ao PR (GitHub)

Palavras-chave `close`, `closes`, `closed`, `fix`, `fixes`, `fixed`, `resolve`, `resolves`, `resolved` seguidas de `#número` (ou `dono/repo#número`) na descrição ou na mensagem de commit fecham a issue no merge. Só valem quando o PR mira a branch padrão do repositório; em outra branch são ignoradas.

## Regras

- Commit já publicado: prefira `git revert`.
- Nunca `push --force`; se for indispensável e autorizado, use `--force-with-lease`.
- Nunca `reset --hard` sem confirmar o que será perdido.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Qualquer comando Git (opções, efeitos) | https://git-scm.com/docs |
| `rebase --autosquash`, `cherry-pick -x`, `bisect run`, `reflog` | Página de cada comando em https://git-scm.com/docs |
| Trailers (`Co-Authored-By`, `Refs`) | https://git-scm.com/docs/git-interpret-trailers |
| Pull requests no GitHub | https://docs.github.com/en/pull-requests |
| Palavras-chave que fecham issues | https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue |
