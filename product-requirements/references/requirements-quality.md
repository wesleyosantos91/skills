# Qualidade de requisitos, privacidade e acessibilidade

## Requisito bem escrito

| Critério | Teste rápido |
| --- | --- |
| Singular | Um "e" ou "ou" na frase costuma esconder dois requisitos |
| Verificável | Dá para escrever um teste ou critério de aceite que passe ou falhe |
| Sem ambiguidade | Dois leitores derivariam os mesmos testes; sem "rápido", "fácil", "adequado" sem métrica |
| Rastreável | Tem ID e origem (evidência, decisão, regulação) |
| Necessário | Se for removido, algum objetivo deixa de ser atendido |

Palavras de obrigação: use "deve" para obrigatório e "deveria" para recomendado, de forma consistente. É a mesma ideia de MUST e SHOULD da RFC 2119/8174, que só tem esse efeito quando o documento declara a convenção.

## Critérios de aceite em Gherkin (português)

Para o Cucumber reconhecer as palavras-chave em português, o arquivo `.feature` começa com `# language: pt`. Palavras-chave oficiais: `Funcionalidade`, `Regra`, `Contexto`, `Cenário`, `Esquema do Cenário`, `Exemplos`, `Dado`/`Dada`/`Dados`/`Dadas`, `Quando`, `Então`, `E`, `Mas`.

```gherkin
# language: pt
Funcionalidade: Segunda via de boleto
  Cenário: Boleto vencido há mais de 30 dias
    Dado um boleto vencido há 31 dias
    Quando o cliente pede a segunda via
    Então o app informa que é preciso renegociar
```

## Dados pessoais (LGPD, Lei 13.709/2018)

Para cada dado pessoal do PRD, registre a finalidade, a base legal e a retenção. Quem decide a base legal é o controlador, com o jurídico ou o DPO; o PRD só a propõe, marcada como `[A confirmar]`.

| Item | Texto da lei |
| --- | --- |
| Princípios (art. 6º) | finalidade, adequação, necessidade, livre acesso, qualidade dos dados, transparência, segurança, prevenção, não discriminação, responsabilização e prestação de contas |
| Bases legais (art. 7º) | I consentimento; II obrigação legal ou regulatória; III políticas públicas; IV estudos por órgão de pesquisa; V execução de contrato ou procedimentos preliminares a pedido do titular; VI exercício regular de direitos em processo; VII proteção da vida; VIII tutela da saúde; IX legítimo interesse; X proteção do crédito |
| Dado sensível (art. 5º, II) | origem racial ou étnica, convicção religiosa, opinião política, filiação a sindicato ou organização religiosa, filosófica ou política, saúde, vida sexual, dado genético ou biométrico |
| Base para dado sensível (art. 11) | Hipóteses próprias e mais restritas; o consentimento precisa ser "de forma específica e destacada, para finalidades específicas" |

Necessidade (art. 6º, III) é o critério para cortar campos do PRD: dado sem uso declarado não entra.

## Acessibilidade

- Sites mantidos por empresas com sede ou representação comercial no Brasil, ou por órgãos de governo, têm acessibilidade obrigatória (Lei 13.146/2015, art. 63).
- A referência técnica internacional é a WCAG 2.2 do W3C, com níveis A, AA e AAA. A meta de nível é uma decisão do produto: registre-a como requisito não funcional, não a presuma.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Texto da LGPD | https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm |
| Guias e regulamentos de proteção de dados | ANPD: https://www.gov.br/anpd/ |
| Lei Brasileira de Inclusão | https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13146.htm |
| Critérios de acessibilidade | WCAG 2.2: https://www.w3.org/TR/WCAG22/ |
| Sintaxe Gherkin e idiomas | https://cucumber.io/docs/gherkin/reference/ |
| Palavras-chave de obrigação | RFC 8174: https://www.rfc-editor.org/rfc/rfc8174 |
