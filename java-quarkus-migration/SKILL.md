---
name: java-quarkus-migration
description: >-
  Exclusiva para projetos Quarkus. Planeja e executa upgrade de versão do
  Quarkus (2.x → 3.x → 4.x e entre streams 3.x): requisitos de Java e Gradle,
  Jakarta EE 10, propriedades renomeadas ou removidas, extensões, REST, Hibernate
  ORM, imagens UBI, AOT/AppCDS e native image, usando quarkus update e o guia de
  migração de cada versão. Use ao subir a versão do Quarkus ou avaliar o impacto.
  Não use para trocar Quarkus por outro framework nem para upgrade só do JDK.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Quarkus Migration

## Objetivo

Levar um projeto Quarkus para uma versão mais nova com build verde e comportamento preservado, cobrindo todos os guias de migração entre a versão atual e a alvo.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Versão atual e alvo (stream) do Quarkus; JDK; Maven ou Gradle | Leia o build (`quarkus.platform.version`) |
| Extensões usadas, inclusive Quarkiverse e de terceiros | Leia o build |
| Modo de execução: JVM, native ou ambos | Leia o build e o Dockerfile |
| Autorização para alterar o projeto | Sem autorização, entregue só o relatório de impacto |

## Fluxo de execução

1. **Guias:** leia **cada** guia de migração entre a versão atual e a alvo (`Migration-Guide-3.x`, `Migration-Guide-4.0`); itens marcados como automáticos são tratados pelo `quarkus update`.
2. **Pré-requisitos:** Java e Gradle mínimos, imagens base (`references/quarkus-versions.md`).
3. **Atualização automática:** `quarkus update` (CLI, opcional `--stream`) ou `./mvnw io.quarkus.platform:quarkus-maven-plugin:<versão>:update -N`; a documentação o declara experimental: revise o diff.
4. **Manual:** itens não automáticos dos guias, propriedades removidas, extensões de terceiros.
5. **Build e testes** em modo JVM e, se usado, native; `@QuarkusTest` e testes de integração.
6. **Desempenho, startup e memória** comparados com o baseline; imagem do container atualizada.
7. **Entrega** com rollback.

## Regras de decisão

- Propriedade antiga que não falha pode simplesmente ser ignorada: compare a configuração efetiva, não só o build verde.
- Extensão sem versão compatível é bloqueio: registre e decida.
- Saltos longos: passe pelas streams intermediárias quando os guias tiverem muitas mudanças manuais.

## Restrições

- Não altere produção nem branches sem autorização; não aceite o diff do `quarkus update` sem revisão.

## Contrato de saída

Relatório de impacto por guia de versão, itens automáticos e manuais, bloqueios, plano com validação e rollback, resultado de testes (JVM e native) e pendências.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/quarkus-versions.md` | Requisitos e quebras de 2.x → 3.x e 3.x → 4.0, comandos de atualização |
