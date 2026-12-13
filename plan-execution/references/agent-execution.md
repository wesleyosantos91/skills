# Execução com agentes: estado, subagentes e retomada

| Tema | Regra | Por quê |
| --- | --- | --- |
| Contexto de subagente | O subagente começa sem a conversa; passe arquivos, critério e comando de verificação no pedido | Ele só sabe o que recebe |
| Resultado de subagente | Verifique arquivos e rode o comando antes de marcar a tarefa | O relato é texto do modelo, não evidência |
| Paralelismo | Só tarefas que não tocam os mesmos arquivos; para isolar, use worktree quando o cliente oferecer | Evita sobrescrita e conflito |
| Retomada | `plan.md` com a próxima ação no topo e `progress.md` com comandos e resultados reais | Outra sessão retoma sem reconstruir o contexto |
| Permissões | Commit, push, instalação e comandos destrutivos seguem a autorização do usuário, não a do plano | Plano aprovado não é autorização de ação externa |

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Subagentes no Claude Code | https://code.claude.com/docs/en/sub-agents |
| Fluxos comuns (planejamento, worktrees) | https://code.claude.com/docs/en/common-workflows |
| Instruções persistentes do projeto | https://code.claude.com/docs/en/memory e https://agents.md/ |
