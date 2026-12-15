---
name: code-simplification
description: >-
  Independente de stack; exemplos em Java. Reduz complexidade acidental de código
  existente sem alterar comportamento, aplicando KISS, YAGNI e SOLID de forma
  pragmática, uma transformação pequena por vez com testes verdes antes e depois.
  Use em todo pedido para simplificar, refatorar, limpar ou deixar mais legível
  um código sem mudar o que ele faz, inclusive trecho curto colado no chat:
  extrair método, retorno antecipado, remover código morto ou parâmetro sem
  uso, trocar classe de dados por record, inline de classe que só repassa,
  melhorar nomes, quebrar classe grande. Use também na fase de refatoração do
  TDD e quando uma revisão apontar duplicação ou abstração desnecessária. Não
  use para mudar comportamento, contratos ou arquitetura aprovada.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Code Simplification

## Objetivo

Deixar o código mais simples de ler e manter, preservando o comportamento observável.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Testes que cobrem o comportamento afetado | Escreva testes de caracterização antes de mexer |
| Convenções do projeto (organização, estilo, formatador) | Siga o padrão dominante no código |

## O que procurar

- Abstração sem segunda implementação real: interface única, factory, camada especulativa.
- Duplicação real de regra de negócio (não só semelhança visual).
- Método longo com vários níveis de abstração; condicionais aninhadas que viram retorno antecipado.
- Nomes que não expressam a intenção do domínio.
- Regra de negócio fora do domínio; SQL fora da camada de persistência.
- Código morto, parâmetros não usados, comentários que repetem o código.
- Recursos da linguagem que simplificam sem obscurecer, limitados à versão do projeto (em Java: `record`, `switch` com pattern matching, `sealed`, `Optional` só como retorno; versões mínimas em `references/refactoring-guide.md`).

## Fluxo de execução

1. Rode os testes do escopo e confirme que passam.
2. Faça uma transformação pequena (extrair método, renomear, inlinar abstração inútil, retorno antecipado).
3. Rode os testes depois de cada transformação.
4. Revise o diff: só mudança estrutural, nenhuma funcional.
5. Commit de refatoração separado de mudança funcional (`refactor(<escopo>): ...`), quando houver autorização para commit.

## Regras de decisão

- Três ocorrências antes de extrair abstração por duplicação; duas parecidas podem divergir.
- Legibilidade ganha de brevidade: não troque laço claro por expressão funcional obscura.
- Mudança de fronteira arquitetural (mover entre módulos, mudar dependências) não é simplificação: precisa de decisão.

## Restrições

- Não introduza dependências para simplificar.
- Não altere assinaturas públicas usadas por outros módulos ou clientes sem tratar como mudança de contrato.
- Não ajuste testes para acompanhar uma mudança de comportamento "acidental".

## Contrato de saída

Lista de transformações aplicadas com motivo, execução dos testes antes e depois (comando e resultado) e o que foi deixado de fora por exigir decisão.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/refactoring-guide.md` | Escolher a transformação e o cuidado que preserva o comportamento; recursos de Java por versão mínima |
