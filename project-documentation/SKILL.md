---
name: project-documentation
description: >-
  Independente de stack. Cria, revisa e mantém documentação técnica versionada
  com o código (README, tutoriais, guias, referências de API, explicações,
  changelog), organizada pelo modelo Diátaxis, com exemplos verificáveis e sem
  afirmar o que não foi comprovado. Use quando a tarefa envolver documentação ou
  quando código, comportamento, configuração ou comandos mudarem. Não use para
  alterar requisitos aprovados ou ADRs aceitos sem autorização, nem para revisão
  só de estilo e clareza de um texto.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Project Documentation

## Objetivo

Documentação navegável, precisa e reproduzível, atualizada junto com a mudança que a tornou desatualizada.

## Hierarquia de autoridade

1. Requisitos aprovados e decisões aceitas (ADRs) são contratos: não os altere sem autorização.
2. Código, testes, scripts e configuração são evidência do comportamento implementado.
3. Guias e README orientam; documentação externa ensina boas práticas, mas não substitui decisões do projeto.

Contrato e implementação divergem: reporte a divergência; não esconda nem ajuste o requisito para o código parecer certo.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Estrutura de documentação do projeto (`docs/`, índices) | Use `references/diataxis.md` para decidir o destino; não crie pastas vazias |
| Público e tarefa do leitor | Pergunte ou infira do pedido, e declare |

## Fluxo de execução

1. Identifique público, tarefa e categoria (tutorial, how-to, referência, explicação).
2. Leia o documento existente, o código e os testes relacionados.
3. Separe comportamento implementado, requisito aprovado e capacidade futura (esta marcada como planejada).
4. Escreva com exemplos mínimos e realistas; não invente comandos, respostas HTTP, saídas de build nem resultados de teste.
5. Diagramas (Mermaid quando ajudar): componentes, direção das dependências, falhas principais e limites.
6. Links internos relativos; externos só para documentação oficial, com versão quando o comportamento depender dela.
7. Atualize o índice quando criar página nova.
8. Verifique: blocos de código executados ou marcados como não verificados, links locais existentes, `git diff --check`.

## Regras de decisão

- Um propósito e um público por página; título descritivo.
- Tutorial e how-to: pré-requisitos, passos, resultado esperado e solução de problemas.
- Referência: contratos exatos e consistentes com o código.
- Evite duplicar regra normativa: aponte para a fonte de verdade.
- Changelog orientado ao leitor (o que muda para quem usa), agrupado por versão, com breaking changes em destaque.

## Restrições

- Não escreva "pronto para produção", "testado" ou "seguro" sem evidência.
- Não afirme ter verificado link, exemplo ou fonte que não verificou.
- Não copie trechos extensos de terceiros; sintetize e cite.

## Contrato de saída

Documentos criados ou alterados, fontes consultadas, verificações executadas, exemplos ou links não verificados e pendências.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/diataxis.md` | Decidir a categoria e a estrutura de uma página |
