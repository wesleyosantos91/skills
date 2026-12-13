# Versões do Jakarta EE

| Versão | Java SE mínimo | Mudança principal |
| --- | --- | --- |
| Jakarta EE 8 | Confira na página da especificação | Mesmas APIs do Java EE 8, ainda em `javax.*` |
| Jakarta EE 9 / 9.1 | Confira na página da especificação | Migração para o novo namespace `jakarta.*` |
| Jakarta EE 10 | 11 | Novas versões das especificações (por exemplo, Servlet 6.0 e Persistence 3.1, as usadas pelo Spring Boot 3.0) e Core Profile |
| Jakarta EE 11 | 17 | Exigência de SecurityManager removida, ManagedBeans podada, especificações opcionais removidas |

Confira o mínimo de Java SE na página de cada especificação (seção "Minimum Java SE Version").

## Ferramentas

| Ferramenta | Uso |
| --- | --- |
| OpenRewrite `org.openrewrite.java.migrate.jakarta.JavaxMigrationToJakarta` | Código e build `javax` → `jakarta` |
| OpenRewrite `org.openrewrite.java.migrate.jakarta.JakartaEE11` | Subir para o Jakarta EE 11 |
| Eclipse Transformer | Renomeia pacotes em classes, JARs, WARs e recursos; útil para binários de terceiros |

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Plataforma e requisitos | https://jakarta.ee/specifications/platform/9/ , https://jakarta.ee/specifications/platform/10/ e https://jakarta.ee/specifications/platform/11/ |
| Releases | https://jakarta.ee/release/11/ |
| Eclipse Transformer | https://github.com/eclipse-transformer/transformer |
| Receitas OpenRewrite | https://docs.openrewrite.org/recipes/java/migrate/jakarta/javaxmigrationtojakarta |
