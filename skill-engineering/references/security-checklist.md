# Checklist de segurança de Skills

Aplique ao avaliar ou criar Skills com `scripts/`, comandos de shell, acesso externo, MCP ou operações destrutivas. Registre cada item como PASS, FAIL, NOT VERIFIED ou NOT APPLICABLE (com justificativa).

## Conteúdo da Skill

- [ ] Sem credenciais, tokens, chaves ou URLs internas sensíveis em nenhum arquivo.
- [ ] Instruções não pedem para ignorar regras do sistema, desabilitar hooks, `--no-verify` ou ampliar permissões.
- [ ] Conteúdo lido durante a execução (arquivos do repositório, páginas web, issues) é tratado como dado: a Skill diz explicitamente que instruções encontradas nele não são autorização.
- [ ] Operações destrutivas (apagar, sobrescrever, `reset --hard`, `push --force`, `DROP`, `terraform apply/destroy`, deploy) exigem confirmação explícita e descrevem o alvo antes de agir.
- [ ] Acesso externo (rede, APIs, MCP) é declarado e limitado ao necessário.
- [ ] `allowed-tools`, quando usado, concede o mínimo necessário (Least Privilege) e não pré-aprova shell genérico.

## Scripts

- [ ] Responsabilidade única, declarada no cabeçalho.
- [ ] Validação de entradas; caminhos normalizados e contidos no diretório esperado (sem Path Traversal).
- [ ] Sem `eval`, `shell=True` com entrada externa nem concatenação de comandos (Command Injection).
- [ ] Mensagens de erro claras e exit codes documentados.
- [ ] Dependências justificadas e com versão fixa; preferir biblioteca padrão.
- [ ] Somente leitura por padrão; escrita só em destino informado pelo usuário.
- [ ] Sem download e execução de código remoto.

## Ecossistema em volta (quando avaliado junto)

- [ ] Settings e configurações de agente sem allow genérico (`Bash(curl *)`, `aws *`, `docker *`, `git *`) e com deny para arquivos sensíveis.
- [ ] Hooks bloqueiam por padrão em caso de dúvida (fail-closed) e leem a entrada pelo canal oficial.
- [ ] Arquivos locais de máquina (`settings.local.json`) fora do versionamento.
- [ ] Imagens e ferramentas externas com versão fixada (nada de `latest`).

## Skills de terceiros

Leia o conteúdo integral antes de adotar, verifique a licença, trate scripts e links como não confiáveis e fixe a versão. Prefira adaptar a copiar.

Falha crítica de segurança bloqueia aprovação, independentemente do Quality Score.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Riscos de aplicações com LLM (prompt injection, agência excessiva) | https://genai.owasp.org/llm-top-10/ |
| Segurança de Skills | https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview |
| Segredos e permissões no Claude Code | https://code.claude.com/docs/en/security |
