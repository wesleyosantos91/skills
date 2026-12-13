# Upgrade em Java, Maven, Gradle e Spring Boot

Documentação oficial: requisitos de sistema e notas de versão do Spring Boot (https://docs.spring.io/spring-boot/system-requirements.html, https://github.com/spring-projects/spring-boot/wiki), versões suportadas do Spring (https://spring.io/projects/spring-boot#support), roteiro de versões do JDK (https://www.oracle.com/java/technologies/java-se-support-roadmap.html), OpenRewrite (https://docs.openrewrite.org/).

## Política

| Situação | Conduta |
| --- | --- |
| Projeto novo | Última versão LTS do Java suportada pelo Spring Boot escolhido |
| Projeto existente em versão LTS | Preservar; migração só por plano aprovado |
| Projeto em versão não LTS | Apontar o risco (suporte curto) e recomendar avaliação; não alterar |
| Spring Boot fora do suporte | Plano de upgrade com saltos por linha de versão |

## Inventário

```bash
./mvnw -v                                   # JDK e Maven efetivos
./mvnw help:effective-pom                    # herança e BOM (pode usar rede)
./mvnw versions:display-dependency-updates   # candidatos (versions-maven-plugin)
./mvnw versions:display-plugin-updates
./gradlew dependencies --configuration runtimeClasspath
./gradlew dependencyUpdates                  # plugin ben-manes, se configurado
```

## Pontos de atenção

- Spring Boot 3.x e 4.x exigem no mínimo Java 17; o suporte a versões mais novas de Java depende da versão de manutenção do Boot.
- JaCoCo, PIT, ArchUnit, Mockito e Byte Buddy leem o class file: confira o suporte à versão de Java alvo.
- Toolchains: o JDK que compila pode diferir do JDK no PATH; registre o efetivo.
- `spring-boot-properties-migrator` (dependência temporária de runtime) reporta propriedades renomeadas na inicialização; remova depois.
- Spring Boot 2 → 3: `javax.*` → `jakarta.*`; Spring Security 6 muda a configuração; siga o guia de migração oficial.
- Suporte (verificado em 12/12/2026): o suporte OSS da linha 3.5 terminou em 30/06/2026. Segundo o endoflife.date (atualizado em 01/12/2026), a linha 4.0.x tem fim do suporte OSS em 31/12/2026 e do comercial em 31/12/2027; a 4.1.x, OSS até 31/07/2027 e comercial até 31/07/2028. A página oficial (https://spring.io/projects/spring-boot#support) não expôs a tabela na consulta, e a política (https://spring.io/support-policy/) só garante 13 meses mínimos por versão minor: confirme no calendário oficial antes de tratar as datas como oficiais. Suporte OSS (gratuito, da comunidade) é diferente de suporte comercial (pago, com prazo maior). Recomende uma versão estável dentro do suporte OSS; nunca atualize as dependências do projeto sem plano aprovado.
- Spring Boot 3 → 4: auto-configuração modular (tecnologias como Flyway exigem o starter próprio, `spring-boot-starter-flyway`), Jackson 3, `@MockBean`/`@SpyBean` removidos em favor de `@MockitoBean`/`@MockitoSpyBean`; siga o guia de migração do 4.0 (https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide).
- Testcontainers 2: artefatos com prefixo `testcontainers-` (`org.testcontainers:testcontainers-postgresql`) e fim do suporte a JUnit 4.
- OpenRewrite automatiza receitas de migração (Spring Boot, JUnit, Jakarta): revise o diff gerado como qualquer outro código.
- Virtual Threads e outras capacidades novas da plataforma são decisões separadas, não efeito automático do upgrade.

## Verificação por passo

Build completo com testes, gates de qualidade (cobertura, mutação quando o risco for alto), testes de integração com Testcontainers e inicialização da aplicação com o health check.
