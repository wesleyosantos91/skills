# Contrato estrutural

## Allowlist da raiz

| Entrada | Tipo | Obrigatoriedade | Responsabilidade |
| --- | --- | --- | --- |
| `SKILL.md` | arquivo | Obrigatório | Instruções para o agente (frontmatter + corpo) |
| `README.md` | arquivo | Opcional | Documentação para pessoas; nunca dependência de execução |
| `scripts/` | diretório | Opcional | Operações executáveis e determinísticas |
| `templates/` | diretório | Opcional | Modelos de artefatos (ADR, relatório, PRD, configuração) |
| `references/` | diretório | Opcional | Conhecimento carregado sob demanda, organizado por assunto |
| `assets/` | diretório | Opcional | Arquivos estáticos (imagens, diagramas, fontes) |

Validação por allowlist exata: nome, tipo e capitalização. Qualquer outra entrada na raiz, inclusive oculta, implica Gate 1 em FAIL. O Gate 1 nunca é `NOT APPLICABLE`. A ausência de componentes opcionais é válida e não reduz nota nem maturidade.

## Proibido em qualquer parte da Skill

- Na raiz: `tests/`, `evals/`, `examples/`, `docs/`, `config/`, `src/`, `CHANGELOG.md`, `AGENTS.md`, `CLAUDE.md`, `Makefile` e qualquer outra entrada fora da allowlist.
- Links simbólicos (inclusive junctions no Windows).
- Diretórios vazios.
- Arquivos ocultos e artefatos de desenvolvimento (`.DS_Store`, `__pycache__/`, `*.pyc`, logs, temporários).
- Referências que escapam da pasta (caminhos iniciados por ../), caminhos absolutos e referências para arquivos inexistentes.
- Usar um diretório permitido para esconder um componente proibido (por exemplo, uma pasta de testes dentro de references).

Exemplos explicativos podem ficar em `references/`. Exemplos usados só como cenário de avaliação ficam na estrutura externa de evals.

## Exemplos

Válida, completa:

```text
java-code-review/
├── SKILL.md
├── README.md
├── scripts/
│   └── validate_code.py
├── templates/
│   └── review-report.md
├── references/
│   ├── architecture-guidelines.md
│   └── security-standards.md
└── assets/
    └── architecture.svg
```

Válida, mínima:

```text
conventional-commits/
└── SKILL.md
```

Inválida (e por quê):

```text
java-quality-gate/
├── SKILL.md
├── config/              # diretório fora da allowlist → mover para templates/
└── references/
    └── ../../docs/dod.md   # referência que escapa → internalizar em references/
```

## Frontmatter (especificação Agent Skills)

| Campo | Regra | Origem |
| --- | --- | --- |
| `name` | 1–64 caracteres, `a-z0-9` e hífen, sem hífen no início/fim nem `--`, igual ao diretório | Obrigatório pela especificação |
| `description` | 1–1024 caracteres; o que faz e quando usar | Obrigatório pela especificação (que também recomenda `SKILL.md` abaixo de 500 linhas, com o detalhe em arquivos separados). No Claude Code, `description` + `when_to_use` são cortados em 1.536 caracteres na listagem (recomendação oficial: caso de uso principal primeiro) e `<`/`>` aparecem escapados |
| `license` | Nome ou arquivo de licença | Opcional |
| `compatibility` | Até 500 caracteres; requisitos de ambiente | Opcional |
| `metadata` | Mapa string → string (por exemplo, `version` e `author`) | Opcional |
| `allowed-tools` | Lista de ferramentas pré-aprovadas | Opcional, experimental |

Campos como `when_to_use`, `disable-model-invocation`, `user-invocable`, `context` e `paths` são extensões do Claude Code: funcionam nele, mas são recusados no upload para o claude.ai e na API. Use-os só no pacote destinado ao Claude Code.

## Dependências externas

Uma Skill é **autossuficiente**: funciona copiada sozinha para outro lugar, sem nenhuma outra Skill instalada e sem acesso a repositórios do autor.

- **Outras Skills:** não dependa nem delegue a elas. O que a Skill precisa saber está no próprio `SKILL.md`, em `references/`, `templates/` ou `scripts/`. A description pode delimitar o que fica de fora ("Não use para medir desempenho") sem nomear outra Skill.
- **Repositórios do autor ou de terceiros:** não cite como fonte nem como exemplo a consultar; o padrão útil é escrito na própria Skill.
- **Links externos:** só para documentação oficial da ferramenta, especificação ou norma (por exemplo, docs.spring.io, postgresql.org, RFCs).
- **Arquivos do projeto do usuário** (por exemplo, `AGENTS.md` ou uma DoD): entrada opcional, com comportamento definido quando ausente.
- **Conhecimento hoje em `docs/` de um repositório:** copie para `references/` da Skill.

## Códigos do validador

| Código | Severidade | Gate | Ação |
| --- | --- | --- | --- |
| `STRUCT-ROOT-FILE`, `STRUCT-ROOT-DIR`, `STRUCT-ROOT-TYPE` | erro | 1 | Mover para um diretório permitido coerente ou para fora da Skill |
| `STRUCT-SKILL-MISSING` | erro | 1 | Criar `SKILL.md` (nome exato) |
| `STRUCT-SYMLINK`, `STRUCT-EMPTY-DIR`, `STRUCT-ARTIFACT` | erro | 1 | Substituir por arquivo real, remover pasta vazia ou artefato |
| `STRUCT-COHERENCE` | alerta | 1 | Conferir se o arquivo está no diretório da sua responsabilidade |
| `FM-*` | erro | 1 | Corrigir o frontmatter conforme a tabela acima |
| `FM-UNKNOWN-KEY`, `PORT-*` | alerta | 1 | Remover o campo ou restringir o pacote ao Claude Code |
| `REF-ESCAPE`, `REF-ABSOLUTE`, `REF-BROKEN` | erro | 1 | Internalizar o conteúdo ou corrigir o caminho |
| `REF-PROJECT-DEPENDENCY`, `REF-PLACEHOLDER` | alerta | 1 | Script do projeto citado sem declaração como entrada, ou link com destino placeholder: declarar ou corrigir |
| `DEP-SKILL-REF` | erro | 1 | Texto que delega a outra Skill: internalizar o conhecimento necessário |
| `REF-ESCAPE-MENTION` | alerta | 1 | Caminho relativo para fora da pasta citado em código inline: confirmar se é dependência real ou só um exemplo |
| `LANG-PATH`, `LANG-ENCODING` | erro | 2 | Renomear para inglês ASCII; salvar em UTF-8 |
| `LANG-NAME`, `LANG-DESC` | alerta | 2 | Heurística: confirmar e corrigir o idioma |
| `CTX-*` | alerta | 4 | Mover conteúdo para `references/` ou `templates/`; encurtar a description |
| `INSTR-EMPTY` | erro | 1 | Escrever as instruções |
| `PKG-*` | erro | 1 | Refazer o pacote com uma única pasta de Skill na raiz e caminhos seguros |

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Formato de Skill (frontmatter, limites, estrutura) | https://agentskills.io/specification |
| Skills no Claude Code | https://code.claude.com/docs/en/skills |
| Boas práticas de autoria | https://docs.claude.com/en/docs/agents-and-tools/agent-skills/best-practices |
