# Spring Boot: requisitos e quebras por versão maior

Fonte: guias oficiais de migração do Spring Boot (conferidos em 13/12/2026).

## 2.x → 3.0

| Tema | Mudança |
| --- | --- |
| Pré-passo | Subir para o último 2.7.x |
| Java | 17 ou superior; Java 8 deixa de ser suportado |
| Framework | Spring Framework 6.0 |
| Jakarta | Especificações do Jakarta EE 10 (Servlet 6.0, JPA 3.1): imports `javax.*` → `jakarta.*` |
| Persistência | Hibernate 6.1 por padrão (ver guias de migração do Hibernate 6.0 e 6.1) |
| Web | Casamento de barra final em URLs desligado por padrão (Spring Framework 6.0) |
| Actuator | Endpoint `httptrace` renomeado para `httpexchanges` |
| Propriedades | `spring-boot-properties-migrator` lista e migra temporariamente |

## 3.x → 4.0

| Tema | Mudança |
| --- | --- |
| Pré-passo | Subir para o último 3.5.x; revisar usos de APIs depreciadas (removidas no 4.0) |
| Java | 17 ou superior; a última LTS é incentivada |
| Framework | Spring Framework 7.x; Jakarta EE 11; Servlet 6.1 |
| Servidor | Undertow removido (não compatível com Servlet 6.1) |
| Módulos | Design modular com módulos e starters menores; "classic starters" ajudam a migrar rápido |
| JSON | Jackson 3 preferido: grupo e pacotes `com.fasterxml.jackson` → `tools.jackson` (exceto `jackson-annotations`); Jackson 2 ainda tem gerenciamento de dependência |
| Nulidade | Anotações JSpecify podem quebrar build com verificador de nulos ou Kotlin |
| Native image | GraalVM 25 ou superior |
| Spock | Integração removida |

Versões posteriores (4.1, 4.2): leia as notas de versão de cada uma; o Spring Boot 4.2 exige Java 17+ e Spring Framework 7.1+.

## OpenRewrite (opcional, diff revisado)

| Receita | Uso |
| --- | --- |
| `org.openrewrite.java.spring.boot3.UpgradeSpringBoot_3_0` | 2.x → 3.0 |
| `org.openrewrite.java.spring.boot4.UpgradeSpringBoot_4_0` | 3.x → 4.0 |

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Migração para 3.0 | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.0-Migration-Guide |
| Migração para 4.0 | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide |
| Requisitos da versão atual | https://docs.spring.io/spring-boot/system-requirements.html |
| Notas de cada versão | https://github.com/spring-projects/spring-boot/wiki (Release Notes) |
| Receitas OpenRewrite | https://docs.openrewrite.org/recipes/java/spring/boot4/upgradespringboot_4_0-community-edition |
