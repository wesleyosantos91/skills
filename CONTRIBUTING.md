# Como contribuir

O [catálogo](README.md#catálogo) reúne procedimentos que funcionam quando alguém copia uma única pasta para o projeto. Ao propor uma mudança, mostre qual pedido do usuário ela resolve e como outra pessoa pode conferir o resultado.

## Escolha o tipo de contribuição

| O que você encontrou | Por onde começar |
| --- | --- |
| Erro no README, link quebrado ou instrução desatualizada | Corrija o trecho e confira o destino do link ou o comando a partir da pasta indicada. |
| A skill certa respondeu mal | Mostre o pedido, a resposta observada e o resultado esperado. Revise o fluxo, o exemplo ou a referência responsável. |
| O agente escolheu a skill errada | Compare as descrições das skills próximas. Acrescente um exemplo de uso e um caso parecido que deve ficar de fora. |
| Uma tarefa ainda sem cobertura | Confira o catálogo e crie uma skill se a tarefa exigir um procedimento próprio. Para um caso específico de um fluxo existente, considere uma referência. |

Se preferir abrir uma [issue](https://github.com/wesleyosantos91/skills/issues), inclua o caminho do arquivo, os passos para reproduzir e a versão do agente quando ela for relevante. Use exemplos fictícios e remova credenciais, dados pessoais e informações internas de logs e capturas de tela.

## Prepare a mudança

Crie uma branch a partir da `main` atualizada. Se usar um fork, clone a sua cópia e escolha `wesleyosantos91/skills` como destino do pull request. O exemplo abaixo serve para quem tem acesso de escrita ao repositório.

```sh
git clone https://github.com/wesleyosantos91/skills.git
cd skills
git switch -c docs/exemplos-de-idempotencia
```

Para uma correção apenas na documentação do repositório, siga para a [validação](#valide-a-mudança). Para criar ou alterar uma skill, confira as convenções a seguir.

## Escreva uma skill independente

Use o [modelo de SKILL.md](skill-engineering/templates/skill-template.md) e mantenha apenas as seções úteis para a tarefa. A pasta [`project-discovery`](project-discovery/) mostra como separar instruções, conhecimento técnico e formato de saída.

```text
project-discovery/
├── SKILL.md
├── references/
│   └── java-spring-checklist.md
└── templates/
    └── project-map.md
```

- **Nome e idioma.** Use inglês em `kebab-case` para o diretório e o campo `name`. Eles devem coincidir. Use o prefixo da tecnologia quando a skill for exclusiva dela, como em `java-concurrency`. Escreva a descrição e as instruções em português brasileiro. Preserve nomes de APIs, comandos e propriedades.
- **Descrição.** Indique a tecnologia ou o caráter independente da tarefa. Explique quando usar a skill e quando o pedido fica fora do escopo. Prefira termos que apareçam em pedidos reais.
- **Procedimento.** Informe as entradas necessárias, como lidar com dados ausentes, os passos verificáveis e o resultado esperado. Diferencie o que o agente pode inspecionar das ações que precisam de autorização.
- **Recursos.** Guarde detalhes em `references/`, modelos em `templates/`, scripts em `scripts/` e arquivos estáticos em `assets/`. Indique quando consultar cada recurso. Só `SKILL.md` é obrigatório. O `README.md` da pasta é opcional.
- **Fontes.** Confira versões e opções na documentação oficial. Termine cada referência com a seção “Onde buscar quando esta referência não cobre”. Separe exigências da especificação de convenções do catálogo.
- **Independência.** Evite caminhos externos, links simbólicos e dependências de outras skills. Mantenha testes, avaliações e arquivos de CI fora da pasta distribuída.

Consulte o [contrato estrutural](skill-engineering/references/structural-contract.md), o [padrão de idiomas](skill-engineering/references/language-standard.md) e, se houver scripts ou acesso externo, o [checklist de segurança](skill-engineering/references/security-checklist.md).

## Valide a mudança

Execute os comandos na raiz do catálogo. Para os scripts, use Python 3.9 ou superior, sem dependências adicionais.

| Escopo | O que conferir |
| --- | --- |
| Documentação | Abra os links e as âncoras na prévia Markdown. Confira as tabelas e teste os comandos que puder executar com segurança. |
| Skill nova ou alterada | Valide a pasta e depois o catálogo inteiro. Se o nome, o escopo ou a quantidade de recursos mudar, atualize a entrada e os totais no [README](README.md). |
| Script | Exercite uma entrada válida e uma inválida em ambiente isolado. Registre a saída, o código de retorno e os efeitos observados. |

Para conferir uma skill específica, substitua `http-idempotency` pela pasta que você alterou.

```sh
python -I -B skill-engineering/scripts/validate_structure.py http-idempotency
python -I -B skill-engineering/scripts/validate_structure.py .
```

Espere código de saída `0` e `Gate 1 FAIL: 0` no resumo. Examine os avisos. O código `1` indica falha na validação e `2` indica problema na entrada. Consulte o [relatório de validação](docs/validacao.md) para interpretar os resultados e conhecer os testes externos.

### Confira o comportamento

Ao mudar o escopo ou o procedimento, inclua exemplos que permitam avaliar a escolha da skill e a qualidade da resposta. Para [`http-idempotency`](http-idempotency/SKILL.md), os casos abaixo exercitam a diferença entre repetir uma operação e consultar um recurso.

| Pedido de exemplo | Resultado esperado |
| --- | --- |
| “Como evitar dois pedidos quando o cliente repete o mesmo POST após um timeout?” | Acionar a skill e explicar o escopo da chave, a concorrência e a resposta à repetição. |
| “Como paginar a lista de pedidos de um cliente?” | Deixar a skill inativa. A pergunta trata de uma consulta. |

Para testar a seleção automática, envie cada pedido em uma sessão nova, sem mencionar o nome da skill. Registre o agente, a versão e o que aconteceu. Se apenas propôs os casos, identifique-os como cenários ainda não executados.

## Envie o pull request

Faça commits pequenos com mensagem em português no padrão [Conventional Commits](semantic-commit/SKILL.md). Depois de preparar os arquivos, revise o que será incluído. O último comando abaixo valida uma mensagem de exemplo.

```sh
git diff --cached --stat
git diff --cached --check
python -I -B semantic-commit/scripts/check_commit_msg.py --message "docs(http-idempotency): esclarece o reenvio de pedidos"
```

Envie a branch para o seu remoto e abra um pull request para `main`. Use o [modelo de descrição](git-delivery/templates/pr-description.md) ou inclua os pontos aplicáveis desta lista.

- [ ] Expliquei o problema e o efeito da mudança com um exemplo.
- [ ] Atualizei o catálogo e conferi os links afetados.
- [ ] Registrei os comandos executados, os resultados e as verificações pendentes.
- [ ] Incluí exemplos dentro e fora do escopo quando alterei a seleção da skill.
- [ ] Revisei o diff para evitar dados sensíveis ou mudanças sem relação com o pedido.
- [ ] Identifiquei a origem e conferi os termos de uso de materiais de terceiros.

O catálogo é distribuído sob a [licença MIT](LICENSE).
