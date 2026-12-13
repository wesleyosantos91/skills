# Qualidade da especificação

## Checklist do modo `validate`

| Item | Reprova quando |
| --- | --- |
| Requisito singular e verificável | Contém dois comportamentos, ou não há como escrever teste que falhe |
| Cenário observável | O `Então` verifica estado interno em vez de resposta, evento, dado persistido ou mensagem |
| Cobertura de cenários | Faltam erro, limite (zero, máximo, vazio) ou concorrência quando a regra depende deles |
| RNF mensurável | Sem métrica, percentil, janela e condição de carga |
| Contratos afetados | Mudança de API, evento ou esquema sem classificação de compatibilidade |
| Rastreabilidade | Requisito sem origem, ou origem sem requisito correspondente |

## Gherkin executável

Arquivo `.feature` em português começa com `# language: pt`; sem isso, o Cucumber não reconhece `Funcionalidade`, `Cenário`, `Dado`, `Quando` e `Então`. Um cenário por comportamento; `Esquema do Cenário` com `Exemplos` para tabelas de limites.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Gherkin (palavras-chave, idiomas, `Regra`, `Exemplos`) | https://cucumber.io/docs/gherkin/reference/ |
| OpenSpec (quando o projeto usa) | https://github.com/Fission-AI/OpenSpec |
| Contratos de API | OpenAPI: https://spec.openapis.org/oas/ ; eventos: https://www.asyncapi.com/docs/reference/specification/latest |
| Palavras-chave de obrigação | RFC 8174: https://www.rfc-editor.org/rfc/rfc8174 |
