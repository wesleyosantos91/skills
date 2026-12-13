---
name: kafka-avro-schema-evolution
description: >-
  Exclusiva para eventos Kafka com Avro e Schema Registry (API compatível com
  Confluent), em qualquer linguagem; exemplos de geração de código em Java/Maven.
  Governa contratos de evento: subject naming strategy, política de
  compatibilidade, checagem antes de registrar, registro controlado (sem
  auto-registro) e evolução sem quebrar consumidores. Use ao criar ou alterar um
  .avsc, configurar serializers ou planejar breaking change em evento. Não use
  para JSON sem schema nem para APIs HTTP.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Kafka Avro Schema Evolution

## Objetivo

Evoluir contratos de evento sem quebrar produtores nem consumidores: o `.avsc` versionado no Git é a fonte, a compatibilidade é verificada antes do registro e as aplicações não registram schemas sozinhas.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Arquivos `.avsc` e onde ficam | Pergunte; proponha uma pasta ou um módulo de contratos versionado |
| Schema Registry e política atual | Consulte `/config`; sem acesso, use só a checagem local e marque a verificação como PARCIAL |
| Ordem de deploy (produtores ou consumidores primeiro) | Pergunte: define a política de compatibilidade |
| Credenciais do Registry | Só por variável de ambiente; nunca no comando nem em arquivo |

## Decisões de base

| Tema | Padrão recomendado | Quando mudar |
| --- | --- | --- |
| Subject naming | `TopicNameStrategy` com um tipo por tópico; com vários tipos no mesmo tópico, `TopicRecordNameStrategy`, ou `TopicNameStrategy` com união de tipos por schema references (exige `use.latest.version=true` no serializer) | Registre em ADR |
| Compatibilidade | `BACKWARD_TRANSITIVE` (consumidores atualizados primeiro, leem todo o histórico retido) | `FORWARD_TRANSITIVE` se produtores sobem primeiro; `FULL_TRANSITIVE` se a ordem não é controlada |
| Registro | `auto.register.schemas=false` nas aplicações; registro pelo pipeline após checagem | — |
| Leitura | Leitor com o schema gerado na build; `use.latest.version` só com motivo (por exemplo, união por references) | — |

## Fluxo de execução

1. Edite o `.avsc` e classifique a mudança (tabela em `references/evolution-rules.md`).
2. Checagem local: `python scripts/check_avro_compat.py diff anterior.avsc novo.avsc --mode backward` (ou `full`).
3. Checagem no Registry, somente leitura: `python scripts/check_avro_compat.py registry --url <url> --subject <subject> novo.avsc`.
4. Incompatível: torne a mudança aditiva (campo com default, alias em vez de renomear) ou siga o processo de breaking change.
5. Gere o código (por exemplo, `avro-maven-plugin` na fase `generate-sources`) e rode os testes de serialização com o schema novo e os antigos.
6. Registre o schema pelo pipeline e só depois faça o deploy das aplicações.
7. Registre a evidência: comandos, saídas e estado (PASS, FAIL, NOT RUN).

## Breaking change

Novo tipo de evento ou novo tópico versionado (`orders.events.v2`), período de convivência com publicação dupla ou tradução, migração dos consumidores, e só depois a desativação do antigo. Decisão registrada em ADR. Versão do evento, versão do schema no subject, versão do tópico e versão da API HTTP são eixos diferentes.

## Restrições

- Não registre schema para testar: use o endpoint de compatibilidade (passo 3), que não grava nada.
- Não troque a política de compatibilidade para aceitar uma mudança.
- Não fixe o schema ID no código; o serializer resolve.
- Não coloque dados pessoais no evento sem necessidade; se houver, justifique a finalidade e minimize.

## Contrato de saída

Classificação da mudança, resultado da checagem local e da checagem no Registry (com política e subject), plano de deploy na ordem correta e, se for breaking change, o plano de convivência.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/evolution-rules.md` | Classificar uma mudança ou decidir política de compatibilidade |
| `scripts/check_avro_compat.py` | Verificar compatibilidade local ou no Registry |
