# Regras de redação técnica

## Linguagem simples

As técnicas abaixo vêm do art. 5º da Lei nº 15.263/2025 (Política Nacional de Linguagem Simples). A lei obriga a administração pública em textos ao cidadão; aqui as técnicas são usadas como **boa prática** para qualquer texto técnico.

| Técnica | Antes | Depois |
| --- | --- | --- |
| Ordem direta e frases curtas | "A configuração, que deve ser feita antes do deploy, caso o ambiente seja novo, é a do banco." | "Em ambiente novo, configure o banco antes do deploy." |
| Uma ideia por parágrafo | Parágrafo com causa, solução e exceção | Três parágrafos ou uma lista |
| Voz ativa | "O arquivo é lido pelo serviço." | "O serviço lê o arquivo." |
| Verbo no lugar de substantivo abstrato | "Realizar a validação do token" | "Validar o token" |
| Sigla por extenso na primeira vez | "Use NMT." | "Use o Native Memory Tracking (NMT)." |
| Mais importante primeiro | Contexto longo antes da ação | Ação ou conclusão na primeira frase |
| Organização esquemática | Comparação em prosa | Tabela ou lista |
| Sem redundância nem palavra vaga | "Basicamente, é muito importante sempre verificar" | "Verifique" |

## Termos normativos

| Nível | pt-BR | Inglês (RFC 2119 / RFC 8174) |
| --- | --- | --- |
| Obrigatório | deve, é obrigatório | MUST, REQUIRED |
| Proibido | não deve, é proibido | MUST NOT |
| Recomendado | recomenda-se, deveria | SHOULD |
| Opcional | pode, é opcional | MAY |

Pelo RFC 8174, só as palavras em MAIÚSCULAS têm o sentido normativo do RFC 2119. Em pt-BR, declare no início do documento qual convenção vale.

## Terminologia

- Um termo por conceito em todo o texto ("pedido" não alterna com "ordem" e "solicitação").
- Glossário quando o texto usa vários termos do domínio.
- Nome de produto, comando, classe e propriedade exatamente como na fonte, em `código`.
- Estrangeirismo só quando for termo técnico de uso corrente; caso contrário, use o equivalente em português.
- Ortografia conforme o Vocabulário Ortográfico da Língua Portuguesa (Volp) e o Acordo Ortográfico vigente.

## Acessibilidade do texto (WCAG 2.2)

| Critério | Regra prática |
| --- | --- |
| 1.1.1 Conteúdo não textual | Imagem informativa tem texto alternativo que transmite a informação; decorativa, alternativo vazio |
| 1.3.1 Informações e relações | Títulos, listas e tabelas com marcação real, não só formatação visual |
| 2.4.4 Finalidade do link | Texto do link diz o destino ("guia de migração do Quarkus 4"), não "clique aqui" |
| 2.4.6 Cabeçalhos e rótulos | Títulos descrevem o conteúdo da seção |
| 1.4.1 Uso de cor | Informação nunca só por cor (por exemplo, status em diagrama) |
| 3.3.1 / 3.3.3 Identificação e sugestão de erro | Mensagem diz o que está errado e como corrigir |

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Lei nº 15.263/2025 (linguagem simples) | https://www2.camara.leg.br/legin/fed/lei/2025/lei-15263-14-novembro-2025-798293-publicacaooriginal-177011-pl.html |
| Redação oficial em pt-BR | https://www.gov.br/pt-br/servicos/consultar-o-manual-de-redacao-da-presidencia-da-republica |
| Ortografia (Volp) | https://www.academia.org.br/nossa-lingua/busca-no-vocabulario |
| Guia de estilo para documentação de desenvolvedores (inglês) | https://developers.google.com/style e https://learn.microsoft.com/en-us/style-guide/welcome/ |
| Voz, títulos e links | https://developers.google.com/style/voice , https://developers.google.com/style/headings e https://developers.google.com/style/link-text |
| Termos normativos | https://www.rfc-editor.org/rfc/rfc2119 e https://www.rfc-editor.org/rfc/rfc8174 |
| Acessibilidade | https://www.w3.org/TR/WCAG22/ |
| Curso de escrita técnica | https://developers.google.com/tech-writing/one |
