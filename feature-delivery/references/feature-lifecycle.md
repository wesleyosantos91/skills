# Ciclo de vida padrão de uma feature

Use quando o projeto não tiver catálogo próprio de estados. Se tiver, o do projeto prevalece.

## Identificação

- IDs sequenciais `FEAT-0001`, `FEAT-0002`…; diretório `FEAT-XXXX-short-description` (descrição curta em inglês, kebab-case).
- Próximo ID = maior já atribuído + 1, conferindo catálogo, diretórios, histórico Git e propostas em andamento.
- IDs são estáveis e nunca reutilizados, inclusive após cancelamento.

## Estados

| Estado | Significado | Quem autoriza ou registra | Evidência de entrada |
| --- | --- | --- | --- |
| Proposta | Demanda registrada, não aprovada | Responsável pela demanda ou agente autorizado | Problema, objetivo, escopo proposto, pendências |
| Aprovada | Escopo e requisitos autorizados | Pessoa responsável pelo produto ou escopo | Decisão verificável, data, versão do escopo, critérios de aceitação |
| Em implementação | Desenvolvimento em andamento | Executor ou agente, dentro da aprovação | Aprovação vigente, branch, plano |
| Em validação | Submetida aos critérios e verificações | Executor ou agente | Diff ou referência, critérios relacionados, resultados e pendências |
| Concluída | Critérios obrigatórios atendidos, com revisão humana | Revisor humano designado | Evidências de aceitação e DoD, documentação, referência da revisão favorável |
| Bloqueada | Impedimento documentado | Agente pode registrar; pessoa autoriza a retomada | Impedimento, impacto, condição de resolução, estado anterior |
| Cancelada | Encerrada sem implementação | Pessoa responsável pelo escopo | Motivo, decisão, impacto nas dependências |

Fluxo ordinário: **Proposta → Aprovada → Em implementação → Em validação → Concluída**.

- Falha de validação pode voltar a **Em implementação** dentro do escopo aprovado.
- Retomada de **Bloqueada** volta ao estado anterior ainda válido; mudança de escopo exige nova aprovação.
- Trabalho parcial antes de um cancelamento deve ter seu destino decidido e documentado por uma pessoa.
- **Concluída** e **Cancelada** encerram o ciclo; nova demanda recebe novo ID com referência à anterior.

PASS, FAIL, SKIP e NOT RUN descrevem verificações, não estados de feature.

## Mudança de escopo

Registre data, escopo anterior, alteração, motivo, impactos (requisitos, BDD, dependências, documentação), decisão e referência. Aguarde a aprovação antes de implementar; se isso impedir a continuidade, registre **Bloqueada**.

## Dependências

Relacione cada dependência por ID, contrato necessário, condição de liberação e impacto de atraso. Distinga dependência obrigatória de simples relação. Dependência não cadastrada é pendência, sem link para arquivo inexistente.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Requisitos verificáveis e palavras-chave (MUST, SHOULD) | RFC 2119 e RFC 8174: https://www.rfc-editor.org/rfc/rfc8174 |
| Cenários BDD | Referência Gherkin: https://cucumber.io/docs/gherkin/reference/ |
| Mensagens de commit | Conventional Commits 1.0.0: https://www.conventionalcommits.org/en/v1.0.0/ |
