# Revisão de atualidade

Conteúdo técnico envelhece: APIs são depreciadas ou removidas, opções mudam de nome, recursos em preview mudam de forma, ferramentas trocam de licença. Conhecimento de treino do modelo também tem data de corte. Por isso, toda Skill criada, alterada ou avaliada passa por uma verificação **na internet**, contra a documentação oficial, antes de ser entregue.

## Quando

- Modo `create` e `refactor`: antes de rodar o validador final.
- Modo `assess`: como parte da dimensão de correção técnica.
- Sempre que um usuário relatar comportamento diferente do que a Skill descreve.

## O que verificar

Liste cada **afirmação sensível a versão** da Skill (corpo, `references/`, `templates/`, `scripts/`):

| Tipo | Exemplos |
| --- | --- |
| API, anotação, classe, função | `StructuredTaskScope.open()`, `@SchedulerLock`, `aws_iam_policy_document` |
| Opção, chave de configuração, flag de CLI | `use_lockfile`, `spring.threads.virtual.enabled`, `-XX:AOTCache` |
| Versão mínima ou recurso "final desde" | "Virtual Threads final no Java 21" |
| Imagem, ferramenta, plugin, ação de CI | `eclipse-temurin:25`, `actions/checkout@v5` |
| Comportamento padrão | "o retry padrão é X", "o endpoint Y é só leitura" |
| Licença ou exigência de conta | Emuladores, imagens, SaaS |
| Status de especificação | RFC publicada × draft; recurso preview × final |
| Contexto da afirmação | O exemplo funciona no cenário descrito (transação, thread, permissão, ordem de execução)? |

## Como verificar

1. Pesquise na internet e confirme na **documentação oficial** (site do projeto, JEP, RFC, changelog, guia de migração). Blog ou fórum serve para achar a pista, nunca como prova.
2. Procure explicitamente por: "deprecated", "removed", "migration guide", "breaking changes" e notas de versão recentes da ferramenta.
3. Para cada afirmação, registre: estado (`OK`, `DEPRECATED`, `REMOVED`, `CHANGED`, `CONTEXT-ERROR`, `NOT_VERIFIED`), URL oficial e data da consulta.
4. Corrija o que estiver errado; quando a recomendação depender de versão, escreva a versão na própria Skill ("a partir do Terraform 1.10").
5. O que não puder ser confirmado online fica `NOT_VERIFIED` no relatório; não afirme atualidade sem consulta.

## Regras de escrita que reduzem envelhecimento

- Prefira citar o conceito e o link oficial a copiar listas longas de opções.
- Fixe versões em exemplos (sem `latest`) e diga a partir de qual versão o padrão vale.
- Recurso em preview ou experimental leva o aviso e a versão em que foi verificado.
- Não afirme "padrão", "recomendado" ou "mais rápido" sem a fonte oficial.

## Registro

No relatório da Skill (fora da pasta da Skill), inclua a tabela:

| Afirmação | Arquivo:linha | Estado | Fonte oficial | Consultado em |
| --- | --- | --- | --- | --- |

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Ciclo de vida de versões (EOL) | Página oficial de suporte ou roadmap de cada projeto (por exemplo, a API de gerações do Spring ou o roadmap do JDK) |
| Depreciações e remoções | Notas de versão e guias de migração oficiais do projeto |
| Vulnerabilidades | https://github.com/advisories e https://nvd.nist.gov/ |
