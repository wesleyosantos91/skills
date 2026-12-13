# Quarkus: requisitos e quebras

Fonte: wiki de guias de migração do Quarkus e guia "Update Quarkus" (conferidos em 13/12/2026). Na data, a versão mais recente é a 4.0.2; as linhas 3.40 e 3.33 seguem com correções.

## 2.x → 3.0

| Tema | Mudança |
| --- | --- |
| Jakarta | Jakarta EE 10 (`javax.*` → `jakarta.*`) |
| Ferramenta | Ferramenta automática de atualização introduzida |
| Outros | CDI, RESTEasy Reactive, REST Client, JPA/Hibernate: ver o guia 3.0 |

Na linha 3.x, o Java 17 passou a ser o mínimo a partir do 3.7.

## 3.x → 4.0

| Tema | Mudança |
| --- | --- |
| Java | 21 mínimo; 25 recomendado |
| Imagens | UBI 10 |
| Gradle | 9.6 mínimo |
| Configuração | Realocações de propriedades antigas removidas (por exemplo, `quarkus.package.jar.appcds.*` → `quarkus.package.jar.aot.enabled`; `quarkus.hibernate-orm.database.generation` → `quarkus.hibernate-orm.schema-management.strategy`; `quarkus.log.console.json` → `quarkus.log.console.json.enabled`) |
| HTTP | Ponto e vírgula deixa de ser delimitador de parâmetros de query; compressão Brotli exige dependência explícita |
| Outros | Logging, ArC, Vert.x, native image, REST, gRPC, Jackson, persistência: ver o guia 4.0 |

## Comandos

```bash
quarkus update                 # CLI; --stream=<stream> para escolher a linha
./mvnw io.quarkus.platform:quarkus-maven-plugin:<versão>:update -N   # Maven; -Dstream=<stream>
```

O comando usa principalmente receitas OpenRewrite e é declarado experimental.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Guias de migração por versão | https://github.com/quarkusio/quarkus/wiki/Migration-Guides |
| Migração para 4.0 | https://github.com/quarkusio/quarkus/wiki/Migration-Guide-4.0 |
| Migração para 3.0 | https://github.com/quarkusio/quarkus/wiki/Migration-Guide-3.0 |
| Atualização automática | https://quarkus.io/guides/update-quarkus |
