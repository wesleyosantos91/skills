---
name: dependency-upgrade
description: >-
  Independente de stack; referência para Java, Maven, Gradle e Spring Boot.
  Planeja e executa, só com aprovação, upgrades de runtime, framework,
  dependências e plugins: inventário, notas de versão, mudanças incompatíveis,
  saltos incrementais, testes de regressão, rollback e comunicação. Use quando
  pedirem upgrade, houver vulnerabilidade conhecida ou fim de suporte. Não use para
  atualizar versões sem pedido, "de carona" em outra tarefa, nem para migração
  de versão maior do JDK, Spring Boot, Quarkus ou Jakarta EE.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Dependency Upgrade

## Objetivo

Atualizar versões de forma previsível e reversível. Primeiro o plano; a execução começa só depois da aprovação dele. **Nenhum upgrade de runtime (JDK, Node, Python) ou de framework principal acontece sem aprovação explícita.**

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Versões atuais com origem (arquivo e linha) | Leia os arquivos de build; versões efetivas por herança ou BOM ficam como incógnita sem permissão para resolver dependências |
| Versão alvo e motivo | Pergunte; para vulnerabilidade, registre o identificador (CVE ou advisory) e a versão corrigida |
| Estado atual do harness | Rode antes de mudar e registre (verde ou o que já falhava) |

## Fluxo de execução

1. **Inventário:** o que muda (runtime, parent ou BOM, dependências gerenciadas, plugins de build e de qualidade) e quem é afetado (CI, imagem base, ambientes, devcontainer).
2. **Compatibilidade:** notas de versão e guias de migração oficiais de cada salto, com link e data da consulta.
3. **Incompatibilidades:** APIs removidas, propriedades renomeadas, mudança de comportamento, deprecações; o que exige código.
4. **Plano incremental:** um salto por vez (última versão de manutenção da linha atual antes da próxima linha), cada passo verificável e com ponto de parada.
5. **Testes de regressão:** suítes existentes e testes novos nos pontos de risco.
6. **Rollback:** revert do commit do passo; atenção a migrações de dados ou formatos que não voltam.
7. **Execução (após aprovação):** passo a passo, com o harness completo em cada passo e o resultado real registrado.
8. **Comunicação:** o que muda para CI, imagens e outros times.

## Regras de decisão

- Ferramentas que leem bytecode ou código gerado (cobertura, mutação, mocks, geradores) precisam suportar a versão alvo: confira antes de declarar compatibilidade.
- Patch de segurança com versão corrigida na mesma linha: menor salto possível.
- Dependência abandonada ou sem versão corrigida: avalie substituição e trate como decisão arquitetural.
- Lockfile ou versões fixadas: atualize por mecanismo do build, não à mão.

## Restrições

- Não altere versão antes da aprovação do plano.
- Não mude limites de quality gates nem desabilite testes para concluir o upgrade.
- Não misture upgrade com outra mudança no mesmo commit.

## Contrato de saída

Plano (inventário, saltos, incompatibilidades com fonte, testes, rollback, riscos) para aprovação; depois, relatório por passo com comandos e resultados reais.

## Exemplo

> Spring Boot 3.5.x → 4.0.x por fim do suporte OSS da linha 3.5 (30/06/2026). Passo 1: última 3.5.x sem avisos de depreciação; passo 2: 4.0.x; passo 3: 4.1.x ou 4.2.x, linhas com suporte OSS vigente (a 4.0.x encerra o OSS em 31/12/2026, segundo a API oficial do Spring). O guia de migração aponta starters modulares (por exemplo, Flyway), Jackson 3 e a remoção de `@MockBean`. Testes: suítes existentes e teste do endpoint de health. Rollback: revert por passo. Java preservado (upgrade de Java é outra decisão).

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/java-spring-upgrade.md` | Projeto Java com Maven, Gradle ou Spring Boot |
