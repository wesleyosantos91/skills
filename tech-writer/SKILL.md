---
name: tech-writer
description: >-
  Independente de stack. Escreve, reescreve e revisa texto técnico com
  qualidade editorial: clareza, linguagem simples, voz ativa, estrutura por
  tarefa do leitor, terminologia e glossário consistentes, guia de estilo,
  acessibilidade do texto, termos normativos (deve, pode), mensagens de erro,
  microcopy, notas de versão, artigos e posts técnicos, em pt-BR ou inglês. Use
  ao revisar ou melhorar a redação de um texto técnico ou definir um guia de
  estilo. Não use para decidir quais documentos o repositório deve ter nem para
  mudar requisitos.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Tech Writer

## Objetivo

Texto técnico que o leitor certo entende na primeira leitura e consegue usar para agir, sem perder precisão técnica nem afirmar o que não foi verificado.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Texto ou assunto, e o objetivo do leitor (aprender, executar, consultar, decidir) | Pergunte; sem objetivo, declare o objetivo assumido |
| Público (iniciante, desenvolvedor experiente, operação, negócio, cidadão) | Infira do pedido e declare |
| Idioma e guia de estilo do projeto | Use o idioma do texto; sem guia, aplique `references/style-rules.md` |
| Fontes técnicas (código, testes, especificação) | Sem fonte, marque afirmações como não verificadas |

## Fluxo de execução

1. **Leitor e tarefa:** quem lê, o que precisa fazer depois de ler e o que já sabe.
2. **Estrutura:** informação mais importante primeiro; títulos que dizem o conteúdo; procedimentos numerados; referência em tabela (`references/text-types.md`).
3. **Redação:** frases curtas, ordem direta, voz ativa, uma ideia por parágrafo, verbos no lugar de substantivos abstratos (`references/style-rules.md`).
4. **Terminologia:** um termo por conceito; sigla por extenso na primeira ocorrência; glossário quando houver mais de alguns termos do domínio.
5. **Precisão:** confira nomes, comandos, valores e versões na fonte; não "melhore" o texto mudando o significado técnico.
6. **Acessibilidade:** hierarquia de títulos, texto de link descritivo, texto alternativo em imagens, sem informação só por cor.
7. **Revisão final:** leia como o leitor-alvo; corte o que não ajuda a tarefa; liste mudanças de sentido, se houver.

## Regras de decisão

- Clareza vence elegância; precisão vence brevidade.
- Termo normativo (deve, não deve, pode) só para exigência real, e com o mesmo sentido em todo o texto.
- Mantenha termos técnicos consagrados (por exemplo, nomes de APIs, comandos e conceitos sem tradução usual); explique-os quando o público não os conhece.
- Exemplo concreto e executável vale mais que explicação abstrata; exemplo não executado é marcado como não verificado.
- Ao revisar texto de outra pessoa, preserve a voz do autor e justifique mudanças que alterem conteúdo.

## Restrições

- Não invente dados, resultados, citações ou fontes; não declare "testado" ou "seguro" sem evidência.
- Não altere requisitos, contratos ou decisões aprovadas ao reescrever.
- Não copie trechos extensos de terceiros; sintetize e cite.

## Contrato de saída

Texto final; para revisões, lista das mudanças relevantes (estrutura, terminologia, conteúdo) separando correção de estilo de mudança de sentido; termos e afirmações que precisam de confirmação técnica.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/style-rules.md` | Redigir ou revisar: linguagem simples, voz, termos normativos, terminologia, acessibilidade, pt-BR |
| `references/text-types.md` | Estruturar um tipo específico: procedimento, referência, conceito, mensagem de erro, microcopy, nota de versão, artigo, runbook |
