---
name: java-jakarta-migration
description: >-
  Exclusiva para Java com APIs Java EE ou Jakarta EE. Migra do namespace javax.*
  para jakarta.* e entre versões do Jakarta EE (8, 9, 10, 11): imports, XML de
  configuração, persistence.xml, web.xml, dependências e servidores de
  aplicação, com Eclipse Transformer e OpenRewrite, e trata bibliotecas que
  ainda usam javax. Use ao migrar código Java EE ou ao subir a versão do
  Jakarta EE. Não use para upgrade do Spring Boot nem troca de framework.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Jakarta Migration

## Objetivo

Trocar o namespace e a versão do Jakarta EE sem misturar `javax.*` e `jakarta.*` da mesma especificação no runtime, com servidor e bibliotecas compatíveis.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Versão atual (Java EE 8 / Jakarta EE 8 ainda em `javax`) e alvo | Leia o build e os descritores XML |
| Runtime: servidor de aplicação ou framework embarcado e versão | Leia o build e o Dockerfile |
| Bibliotecas de terceiros que usam APIs `javax.*` de EE | `jdeps` ou busca por imports no código e nas dependências |
| Autorização para alterar o projeto | Sem autorização, entregue só o relatório de impacto |

## Fluxo de execução

1. **Inventário:** imports `javax.*` que pertencem ao EE (não confundir com `javax.*` do Java SE, como `javax.crypto`, `javax.net`, `javax.sql`), descritores XML, dependências e o servidor.
2. **Alvo:** escolha a versão do Jakarta EE conforme Java e runtime (`references/jakarta-versions.md`).
3. **Dependências:** troque as APIs para os artefatos `jakarta.*`; atualize servidor e bibliotecas para versões que usam `jakarta`.
4. **Código e recursos:** OpenRewrite `JavaxMigrationToJakarta` (código e build) ou Eclipse Transformer (inclusive binários e arquivos de recurso); revise o diff.
5. **Descritores:** namespaces e versões de `persistence.xml`, `web.xml`, `beans.xml`, `faces-config.xml`; nomes de propriedades `javax.persistence.*` → `jakarta.persistence.*`.
6. **Build, testes e implantação** no runtime alvo.

## Regras de decisão

- Biblioteca sem versão `jakarta` é bloqueio: substitua, transforme o binário com o Eclipse Transformer (registrado) ou aguarde.
- Não migre `javax.*` do Java SE.
- Trate a troca de namespace (9) e a troca de versão das especificações (10, 11) como passos separados quando houver bloqueios.

## Restrições

- Não altere produção nem branches sem autorização; não aplique transformação sem revisar o resultado.

## Contrato de saída

Inventário (imports, descritores, dependências, servidor), bloqueios, plano em passos com validação e rollback, resultado de testes e pendências.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/jakarta-versions.md` | Requisitos de cada versão do Jakarta EE e ferramentas de migração |
