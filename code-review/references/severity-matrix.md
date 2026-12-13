# Matriz de severidade

| Severidade | Critério | Exemplos | Efeito no veredito |
| --- | --- | --- | --- |
| Critical | Dano imediato ou irreversível se integrado | Segredo exposto; perda ou corrupção de dados; injeção explorável; quebra de contrato público sem versionamento; teste desabilitado para passar | Bloqueia sozinho |
| High | Defeito provável em uso normal ou violação de regra do projeto | Erro não tratado em fluxo principal; condição de corrida; transação incorreta; regra de arquitetura violada; comportamento novo sem teste | Bloqueia, salvo plano de correção aceito pelo responsável |
| Medium | Defeito em caso de borda ou dívida que dificulta evolução | Limite não tratado; duplicação real; abstração especulativa; log sem contexto | Não bloqueia; deve ser tratado ou registrado |
| Low | Melhoria opcional | Nome mais claro; simplificação local | Não bloqueia |

## Veredito

| Veredito | Quando |
| --- | --- |
| REQUEST CHANGES | Há ao menos um Critical, ou um High sem plano de correção aceito |
| COMMENT | Sem bloqueio, mas há Medium relevante |
| APPROVE | Só Low, ou nenhum achado |

## Equivalências com rótulos usados por outras ferramentas e times

| Esta matriz | BLOCKER / WARNING / SUGGESTION | CRÍTICO / ALTO / MÉDIO / BAIXO |
| --- | --- | --- |
| Critical, High | BLOCKER | CRÍTICO, ALTO |
| Medium | WARNING | MÉDIO |
| Low | SUGGESTION | BAIXO |

## Regras

- Todo achado tem cenário concreto de falha: entrada, estado e resultado errado.
- Suspeita não confirmada não passa de Medium; diga o que falta para confirmar.
- Severidade não é negociada pelo tamanho do diff nem pela urgência.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Severidade de vulnerabilidade | CVSS v4.0: https://www.first.org/cvss/ |
| Práticas de code review | Google Engineering Practices: https://google.github.io/eng-practices/review/ |
| O que verificar em segurança | OWASP Code Review Guide: https://owasp.org/www-project-code-review-guide/ ; ASVS: https://owasp.org/www-project-application-security-verification-standard/ ; Cheat Sheets: https://cheatsheetseries.owasp.org/ |
