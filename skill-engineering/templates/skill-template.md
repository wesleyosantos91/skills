---
name: skill-name
description: >-
  <O que a Skill faz, em uma frase>. Use quando <gatilhos concretos, nas palavras
  que o usuário usaria>. Não use para <casos parecidos fora do escopo>.
metadata:
  version: "0.1.0"
  author: "wesleyosantos91"
---

# <Nome legível da Skill>

<!--
Inclua só as seções necessárias. Uma Skill simples pode ter apenas Objetivo,
Fluxo de execução e Contrato de saída. Remova este comentário e as seções não usadas.
-->

## Objetivo

<Resultado que a Skill entrega, em uma ou duas frases.>

## Quando utilizar

- <Gatilho concreto 1>
- <Gatilho concreto 2>

## Quando não utilizar

- <Caso parecido que fica fora do escopo, descrito pelo assunto>.

## Contrato de entrada

| Entrada | Obrigatória | Se ausente |
| --- | --- | --- |
| <entrada> | sim/não | <comportamento: perguntar, assumir padrão declarado, parar> |

## Fluxo de execução

1. <Passo verificável: o que fazer e como saber que terminou.>
2. <Passo verificável.>

## Regras de decisão

- Se <condição>, então <ação>; senão, <ação>.

## Restrições

- <O que a Skill não autoriza: operações destrutivas, escopo fora do pedido.>

## Tratamento de erros

| Situação | Comportamento |
| --- | --- |
| <erro ou entrada inválida> | <parar e informar / alternativa> |

## Contrato de saída

<Formato exato do resultado: arquivos gerados, seções do relatório, campos.>

## Critérios de aceite

- [ ] <Critério verificável.>

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/<assunto>.md` | <condição> |
