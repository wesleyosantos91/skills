# Destinos de aprendizado e como cada ferramenta os lê

| Destino | Como é carregado | Cuidado |
| --- | --- | --- |
| `AGENTS.md` | Convenção aberta lida por vários agentes de código; o arquivo mais próximo do diretório editado tem precedência | Curto e acionável; regra que depende de contexto vai para o guia específico |
| `CLAUDE.md` (projeto, usuário, diretório) e `.claude/rules/` | O Claude Code carrega no início os arquivos do diretório de trabalho e dos acima dele; os de subdiretórios entram quando o agente lê ou edita um arquivo ali. Os arquivos se somam, não se sobrepõem | Instruções que se contradizem são resolvidas de forma arbitrária: procure conflito antes de acrescentar. Tudo que é carregado no início custa contexto em toda sessão |
| Guia operacional (`docs/`) | Lido sob demanda | Bom destino para diagnóstico de falhas específicas |
| ADR | Lido sob demanda | Decisão arquitetural; nunca reescreva ADR aceito, crie um que o substitua |

Formato de postmortem sem culpa (foco em sistema e processo, não em pessoas) é a referência para aprendizados de incidentes.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Formato e precedência do `AGENTS.md` | https://agents.md/ |
| Memória e `CLAUDE.md` no Claude Code | https://code.claude.com/docs/en/memory |
| Cultura de postmortem | https://sre.google/sre-book/postmortem-culture/ |
| ADR | https://adr.github.io/ |
