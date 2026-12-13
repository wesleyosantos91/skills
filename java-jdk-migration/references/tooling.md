# Ferramentas e ajustes de build

## Análise

```bash
jdeps --jdk-internals --multi-release 25 --class-path 'libs/*' app.jar   # uso de APIs internas
jdeps --print-module-deps --ignore-missing-deps app.jar                  # módulos usados (base para jlink)
jdeprscan --release 25 --for-removal app.jar                             # APIs depreciadas para remoção
java -XX:+PrintFlagsFinal -version                                       # flags da versão alvo
```

Rode as ferramentas **do JDK alvo**.

## OpenRewrite (opcional, diff revisado)

| Receita | Uso |
| --- | --- |
| `org.openrewrite.java.migrate.Java8toJava11` | 8 → 11 |
| `org.openrewrite.java.migrate.UpgradeToJava17` | Até 17 |
| `org.openrewrite.java.migrate.UpgradeToJava21` | Até 21 |
| `org.openrewrite.java.migrate.UpgradeToJava25` | Até 25 |

Execute via plugin Maven ou Gradle do OpenRewrite (`rewrite-maven-plugin`, `org.openrewrite.rewrite`) em branch própria; aplicar receitas exige autorização.

## Build e container

| Item | Ajuste |
| --- | --- |
| Maven | `maven.compiler.release`; plugins de compilador e Surefire em versões que suportam o alvo |
| Gradle | `java { toolchain { languageVersion = JavaLanguageVersion.of(25) } }`; versão do Gradle compatível com o JDK alvo |
| Bytecode em runtime | Mockito, ByteBuddy, Lombok, Jacoco, agentes de APM: versões que reconhecem o novo formato de classe |
| Dockerfile | Imagem base do JDK/JRE alvo; flags revisadas |
| CI | Matriz com a versão alvo antes de trocar o padrão |

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| `jdeps` | https://docs.oracle.com/en/java/javase/25/docs/specs/man/jdeps.html |
| `jdeprscan` | https://docs.oracle.com/en/java/javase/25/docs/specs/man/jdeprscan.html |
| Receitas OpenRewrite | https://docs.openrewrite.org/recipes/java/migrate/upgradetojava25 |
| Compatibilidade Gradle × JDK | https://docs.gradle.org/current/userguide/compatibility.html |
