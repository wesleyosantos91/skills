# Matriz de compatibilidade por tipo de contrato

Legenda do nível de exigência: **Norma** (especificação ou documentação oficial do produto), **Convenção** (prática consolidada sem norma; declare como tal no relatório).

## HTTP / OpenAPI (Convenção: não há norma que defina "breaking change" de API)

| Mudança | Classificação | Observação |
| --- | --- | --- |
| Novo endpoint, novo campo opcional na requisição | Compatível | |
| Novo campo na resposta | Compatível para cliente tolerante | Quebra quem valida resposta com schema fechado (`additionalProperties: false`) |
| Novo valor de enum na **resposta** | Risco | Cliente com `switch` exaustivo ou desserialização estrita quebra |
| Campo opcional que vira obrigatório, novo campo obrigatório na requisição | Quebra | Use expand/contract: aceite ausência por um período e registre quem não envia |
| Remover ou renomear campo, mudar tipo ou formato | Quebra | |
| Mudar status de sucesso ou de erro, mudar semântica de método | Quebra | Semântica dos métodos e status: RFC 9110 (Norma) |
| Restringir validação (tamanho, regex) | Quebra para dados já aceitos | Meça quantos dados atuais violam a nova regra |

## Eventos com Schema Registry (Norma da ferramenta)

| Modo | Garante | Mudanças permitidas |
| --- | --- | --- |
| `BACKWARD` (padrão do Confluent Schema Registry) | Consumidor novo lê dados antigos | Remover campo; adicionar campo **com default** |
| `FORWARD` | Consumidor antigo lê dados novos | Adicionar campo; remover campo com default |
| `FULL` | Os dois sentidos | Adicionar ou remover só campos com default |
| `*_TRANSITIVE` | Contra todas as versões, não só a última | Use quando há reprocessamento de histórico |

Protobuf (Norma, guia oficial): nunca reutilize número de campo; reserve (`reserved`) números e nomes removidos; não mude o tipo do campo; não adicione campo `required`.

Kafka (Norma, documentação de operações): aumentar o número de partições não redistribui os dados existentes e muda o mapeamento `hash(chave) % partições`; quem depende de ordem por chave é afetado. Trate como mudança de contrato.

## Banco PostgreSQL (Norma, documentação do `ALTER TABLE`)

| Operação | Efeito | Alternativa segura |
| --- | --- | --- |
| `ADD COLUMN` sem default ou com default **não volátil** | Só metadados, sem reescrita | |
| `ADD COLUMN` com default volátil (`clock_timestamp()`), coluna gerada armazenada ou identity | Reescreve a tabela e os índices | Adicione sem default e preencha em lotes |
| `ALTER COLUMN TYPE` | Reescreve, exceto tipo binariamente coercível sem mudar o conteúdo; índices podem ser reconstruídos | Coluna nova + migração em lotes + troca |
| `SET NOT NULL` | Varre a tabela inteira | `ADD CONSTRAINT ... CHECK (col IS NOT NULL) NOT VALID`, depois `VALIDATE CONSTRAINT` (lock `SHARE UPDATE EXCLUSIVE`); com o CHECK válido, o `SET NOT NULL` pula a varredura |
| `ADD FOREIGN KEY` / `CHECK` | Valida as linhas existentes | `NOT VALID` + `VALIDATE CONSTRAINT` em passo separado |
| `CREATE INDEX` | Bloqueia escritas | `CREATE INDEX CONCURRENTLY` (fora de transação) |

Toda operação de `ALTER TABLE` espera o lock da tabela: defina `lock_timeout` para não enfileirar o tráfego atrás da migração.

## Bibliotecas e configuração

- Biblioteca publicada: mudança incompatível de API pública incrementa MAJOR (Semantic Versioning, Norma da especificação).
- Configuração: chave renomeada ou removida quebra quem a define; mantenha a antiga como alias com aviso por um período.
- Valor padrão alterado: mudança de comportamento para todos que não definiam a chave; trate como contrato.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Semântica HTTP | RFC 9110: https://www.rfc-editor.org/rfc/rfc9110 |
| Modos de compatibilidade do Schema Registry | https://docs.confluent.io/platform/current/schema-registry/fundamentals/schema-evolution.html |
| Evolução de Protobuf | https://protobuf.dev/best-practices/dos-donts/ e https://protobuf.dev/programming-guides/proto3/ |
| Partições do Kafka | https://kafka.apache.org/41/operations/basic-kafka-operations/ |
| Locks e reescrita no PostgreSQL | https://www.postgresql.org/docs/current/sql-altertable.html e https://www.postgresql.org/docs/current/explicit-locking.html |
| Versionamento de bibliotecas | https://semver.org/ |
