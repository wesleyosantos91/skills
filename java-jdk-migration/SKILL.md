---
name: java-jdk-migration
description: >-
  Exclusiva para Java. Planeja e executa a troca de versão do JDK entre LTS (8,
  11, 17, 21, 25): inventário com jdeps e jdeprscan, APIs e módulos removidos,
  encapsulamento forte, flags removidas, mudanças de padrão (UTF-8, coletor,
  Security Manager, agentes dinâmicos), compatibilidade de dependências e
  plugins de build, imagens de container e validação de desempenho. Use ao
  subir ou avaliar a versão do Java de um projeto. Não use para trocar versão
  de framework sem mudar o JDK.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# JDK Migration

## Objetivo

Levar o projeto de uma versão do JDK para outra com o build verde, comportamento preservado e desempenho comparado com o baseline, em passos pequenos e reversíveis.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Versão atual e alvo do JDK, distribuição | Leia o build (`maven.compiler.release`, toolchain do Gradle) e o Dockerfile |
| Framework e versão (Spring Boot, Quarkus, Jakarta EE) | Leia o build: o framework pode exigir ou impedir o salto |
| Cobertura de testes e ambiente de homologação | Sem testes, o primeiro passo é rede de segurança |
| Autorização para alterar o projeto | Sem autorização, entregue só o relatório de impacto |

## Fluxo de execução

1. **Inventário:** `jdeps --jdk-internals` e `jdeps --multi-release <alvo>` no artefato e dependências; `jdeprscan --release <alvo> --for-removal`; flags da JVM no Dockerfile, scripts e task definitions.
2. **Matriz de bloqueios:** API ou módulo removido, acesso a internals, flag removida, dependência ou plugin incompatível, mudança de padrão (`references/version-changes.md`).
3. **Ordem:** atualize build e plugins (compilador, Surefire, ferramentas de bytecode como Mockito/ByteBuddy, Lombok, Jacoco) **antes** do código; um salto de LTS por vez quando houver bloqueios.
4. **Automação opcional:** receitas OpenRewrite (`UpgradeToJava17`, `UpgradeToJava21`, `UpgradeToJava25`) com diff revisado, nunca aplicadas às cegas.
5. **Build e testes** na versão alvo; corrija as quebras pela causa, não com `--add-opens` genérico.
6. **Runtime:** imagem base, flags revisadas, coletor confirmado (a ergonomia pode mudar), comparação de desempenho com o baseline.
7. **Entrega:** rollback definido (imagem anterior), observação pós-deploy de erros, GC, CPU e memória.

## Regras de decisão

- `--add-opens` / `--add-exports` só como paliativo registrado com dono e prazo; a correção é atualizar a biblioteca.
- Flag removida impede a JVM de iniciar ou é ignorada com aviso: trate como bloqueio.
- Compile com `--release <alvo>` para garantir a API da versão.
- Recursos em preview não entram em produção sem autorização.
- Escopo: até o JDK 25; versões posteriores ficam fora desta skill.

## Restrições

- Não altere produção nem branches sem autorização; não declare compatibilidade sem build e testes na versão alvo.
- Não troque framework junto com o JDK no mesmo passo, salvo quando a nova versão do framework for requisito.

## Contrato de saída

Relatório de impacto (bloqueios com arquivo, dependência e correção), plano em passos com validação e rollback, resultado de build e testes na versão alvo, comparação de desempenho e pendências.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/version-changes.md` | Saber o que muda entre 8, 11, 17, 21 e 25 e como detectar cada quebra |
| `references/tooling.md` | Usar jdeps, jdeprscan, OpenRewrite e ajustar build, plugins e container |
