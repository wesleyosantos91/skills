# Regras de evolução Avro

**BACKWARD**: o schema novo lê dados escritos com o anterior (atualize consumidores primeiro). **FORWARD**: o schema anterior lê dados escritos com o novo (atualize produtores primeiro). **FULL**: as duas coisas. O sufixo `_TRANSITIVE` compara com todas as versões, não só a última; prefira-o quando o tópico retém eventos antigos.

| Mudança | BACKWARD | FORWARD | Como fazer com segurança |
| --- | --- | --- | --- |
| Adicionar campo com default | Sim | Sim | Padrão preferido |
| Adicionar campo sem default | **Não** | Sim | Dê um default (`null` com união `["null", T]`, com `null` primeiro) |
| Remover campo com default | Sim | Sim | |
| Remover campo sem default | Sim | **Não** | Adicione default antes, em versão anterior |
| Renomear campo | **Não** | **Não** | Use `aliases` no leitor, ou adicione o novo e descontinue o antigo |
| Promover tipo (`int` → `long`, `float` → `double`) | Sim | **Não** | |
| Mudar tipo incompatível (`string` → `int`) | **Não** | **Não** | Campo novo |
| Adicionar símbolo a enum | Sim | **Não** (sem `default` no enum) | Declare `default` no enum desde a primeira versão |
| Remover símbolo de enum | **Não** (sem `default`) | Sim | |
| Adicionar tipo a uma união | Sim | **Não** | |

## Convenções

- Namespace e nome do record estáveis: mudá-los muda o subject em `RecordNameStrategy` ou `TopicRecordNameStrategy`.
- Tempo como `timestamp-millis` (ou `-micros`) em UTC.
- Valores monetários como `decimal` lógico com precisão e escala, nunca `float` ou `double`.
- Separe metadados (`eventId`, `occurredAt`, `correlationId`) do payload num record próprio.
- Documente cada campo com `doc`.

## Checagem local versus Registry

`scripts/check_avro_compat.py diff` cobre as regras acima de forma heurística (campos, aliases, enums, uniões, promoções). A resposta autoritativa é a do Schema Registry, que aplica a política configurada no subject; trate a checagem local como filtro rápido no desenvolvimento e na CI.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Regras de resolução de schema (o que é compatível) | Especificação Avro, seção "Schema Resolution": https://avro.apache.org/docs/++version++/specification/ (escolha a versão em uso) |
| Tipos de compatibilidade e ordem de deploy | https://docs.confluent.io/platform/current/schema-registry/fundamentals/schema-evolution.html |
| Subject naming strategies e configuração dos serializers | https://docs.confluent.io/platform/current/schema-registry/fundamentals/serdes-develop/index.html |
| API REST do Registry | https://docs.confluent.io/platform/current/schema-registry/develop/api.html |
| Geração de código Java | https://avro.apache.org/docs/++version++/getting-started-java/ |
