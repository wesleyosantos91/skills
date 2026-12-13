# Padrão de idiomas

A estrutura técnica é reconhecível internacionalmente; o conhecimento é acessível a engenheiros brasileiros.

| Inglês | Português brasileiro |
| --- | --- |
| `name` da Skill, nomes de arquivos e diretórios | `description` |
| Chaves do frontmatter | Títulos e seções do `SKILL.md` |
| Identificadores, variáveis, funções, classes | Instruções, fluxos, regras de decisão, restrições |
| Comandos, propriedades de configuração, APIs | `README.md`, `references/`, texto dos `templates/` |
| Contratos técnicos de integração | Comentários explicativos de código |
| Termos consolidados da indústria | Mensagens ao usuário, relatórios, critérios de aceite |

## Termos que não se traduzem

Pull Request, Code Review, Clean Architecture, Domain-Driven Design, Event-Driven Architecture, Progressive Disclosure, Context Engineering, Prompt Engineering, Quality Gates, Design Patterns, Framework, Benchmark, Timeout, Retry, Circuit Breaker, Thread Safety, Idempotency, Observability, Deployment, Rollback, Throughput, Latency, Backpressure, Feature Toggle. Use-os naturalmente no texto em português.

## Restrições

- Não duplique instruções em dois idiomas.
- Não traduza identificadores de especificações, comandos, APIs ou chaves de configuração.
- Preserve o idioma de contratos externos (por exemplo, Skills geradas por uma CLI de terceiros): registre como `NOT APPLICABLE` com justificativa.
- Não presuma que um idioma economiza tokens sem medir.
- Valide o acionamento com pedidos em português e em inglês.

## Nomes que revelam a especialização

- Skill específica de uma stack: prefixo da stack (`java-quality-gates`, `java-spring-patterns`, `go-testing`), e a description começa por "Exclusiva para projetos <stack>".
- Skill de processo, válida para qualquer stack: sem prefixo (`code-review`, `git-delivery`), e a description começa por "Independente de stack".
- Skill de processo com referências de uma stack: sem prefixo, e a description diz quais stacks as referências cobrem.
- Arquivo de `references/` específico de stack ou plataforma também leva o prefixo (`java-spring-persistence.md`, `aws-cloudwatch.md`), e a tabela de referências do SKILL.md diz quando carregá-lo.
- Termo de uma stack dentro de Skill independente aparece rotulado ("em Java/Spring: Actuator").

## Sinais de não conformidade

- `name` com palavra em português (`analise-de-codigo` → `code-analysis`; `prd-produto` → `product-requirements`).
- `description` em inglês, placeholder ("Skill importada…") ou com variável não resolvida (`$name`).
- Texto sem acentuação ("decisao", "padroes") ou com caractere U+FFFD (encoding corrompido).
- Títulos em inglês com corpo em português, ou o contrário, sem que seja termo consolidado.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Palavras-chave de requisito | RFC 2119 e RFC 8174: https://www.rfc-editor.org/rfc/rfc8174 |
| Mensagens de commit | https://www.conventionalcommits.org/en/v1.0.0/ |
| Estilo de escrita técnica | https://developers.google.com/style |
