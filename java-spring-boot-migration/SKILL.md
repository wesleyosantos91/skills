---
name: java-spring-boot-migration
description: >-
  Exclusiva para projetos Spring Boot. Planeja e executa upgrade de versão
  maior do Spring Boot (2.x → 3.x → 4.x): pré-requisitos de Java e Spring
  Framework, javax → jakarta, propriedades renomeadas, Spring Security, Hibernate,
  Jackson 3, starters modulares, Undertow removido, APIs depreciadas removidas,
  Actuator, observabilidade e native image. Use ao subir a versão maior do Spring
  Boot ou avaliar o impacto dela. Não use para trocar Spring por outro framework
  nem para upgrade só do JDK.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Spring Boot Migration

## Objetivo

Levar um projeto Spring Boot para a próxima versão maior com build verde, comportamento preservado e cada quebra resolvida pela causa, seguindo o guia oficial de migração.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Versão atual e alvo do Spring Boot; versão do JDK | Leia o build |
| Starters, Spring Cloud e bibliotecas de terceiros com dependência do Spring | Leia o build e a árvore de dependências |
| Cobertura de testes | Sem testes de integração, crie a rede de segurança antes |
| Autorização para alterar o projeto | Sem autorização, entregue só o relatório de impacto |

## Fluxo de execução

1. **Última versão da linha atual primeiro:** o guia oficial manda subir para o último 2.7.x antes do 3.0 e para o último 3.5.x antes do 4.0; elimine o uso de APIs depreciadas nessa etapa.
2. **Pré-requisitos:** JDK exigido, Spring Cloud e bibliotecas compatíveis com a versão alvo (`references/boot-versions.md`).
3. **Propriedades:** adicione temporariamente `spring-boot-properties-migrator` (runtime) para listar e migrar propriedades renomeadas; remova-o ao final.
4. **Código:** javax → jakarta (3.0), Spring Security, Hibernate, Jackson 3 (4.0), starters, APIs removidas; OpenRewrite opcional com diff revisado.
5. **Build e testes;** depois testes de contrato, integração e smoke do Actuator, segurança e observabilidade.
6. **Desempenho e startup** comparados com o baseline; native image validado à parte, se usado.
7. **Entrega** com rollback (versão anterior do artefato).

## Regras de decisão

- Uma versão maior por vez; Spring Cloud precisa do release train compatível.
- Biblioteca sem versão compatível é bloqueio: registre e decida (substituir, aguardar, isolar).
- Avisos de depreciação da versão atual são a lista de trabalho para a próxima.
- Sem mudança funcional no mesmo PR da migração.

## Restrições

- Não altere produção nem branches sem autorização; não aplique receitas automáticas sem revisar o diff.
- Não deixe `spring-boot-properties-migrator` no artefato final.

## Contrato de saída

Relatório de impacto por categoria (build, propriedades, código, segurança, persistência, serialização, observabilidade), plano em passos com validação e rollback, resultado de testes, pendências e bloqueios.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/boot-versions.md` | Requisitos e quebras de 2.x → 3.x e 3.x → 4.x, receitas OpenRewrite |
