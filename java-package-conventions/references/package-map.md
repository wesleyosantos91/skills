# Mapa de pacotes por funcionalidade

Esta é uma convenção de organização. A base vem do projeto. Na tabela, cada sufixo é relativo a `<base>.feature.<funcionalidade>`. Use apenas os ramos necessários.

| Responsabilidade da classe | Sufixo do pacote |
| --- | --- |
| Controller e tratamento de erros da API REST v1 | `api.rest.v1` |
| Dados de entrada, saída e conversão do transporte REST | `api.rest.v1.request`, `api.rest.v1.response`, `api.rest.v1.mapper` |
| Servidor gRPC ou recebimento de webhook | `api.grpc`, `api.webhook` |
| Chamadas externas por HTTP, gRPC ou envio de webhook | `client.http`, `client.grpc`, `client.webhook` |
| Consumo, publicação ou contrato de mensagens Kafka | `messaging.kafka.consumer`, `messaging.kafka.producer`, `messaging.kafka.contract` |
| Integração com SQS, SNS ou RabbitMQ | `messaging.sqs`, `messaging.sns`, `messaging.rabbitmq` |
| Coordenação de operações, comandos e resultados da aplicação | `service` |
| Entidade, objeto de valor ou política de negócio | `domain.entity`, `domain.valueobject`, `domain.policy` |
| Evento ou exceção que expressa uma regra do domínio | `domain.event`, `domain.exception` |
| Implementação do acesso a dados ou mapeamento dos resultados da persistência | `persistence.repository`, `persistence.mapper` |
| Disparo de tarefa agendada | `scheduler` |
| Leitura, processamento ou escrita de lote | `batch.reader`, `batch.processor`, `batch.writer` |

Preserve a versão real do contrato no caminho REST. O exemplo usa `v1`. Uma versão de API não se propaga ao pacote de domínio.

Fora de `feature`, use `<base>.shared.exception`, `<base>.shared.validation`, `<base>.shared.observability` ou `<base>.shared.configuration` para responsabilidades transversais. Uma validação de preço que só faz sentido para produtos continua na funcionalidade de produto.

## Exemplo de conversão parcial

Para a base `com.example.catalog`, o pedido é reorganizar somente o cadastro de produtos. Os nomes abaixo são relativos à base. Neste exemplo, `ProductRepository` executa o acesso aos dados.

| Classe | Origem | Destino |
| --- | --- | --- |
| `ProductController` | `controller` | `feature.product.api.rest.v1` |
| `CreateProductRequest` | `dto` | `feature.product.api.rest.v1.request` |
| `ProductService` | `service` | `feature.product.service` |
| `Product` | `model` | `feature.product.domain.entity` |
| `Price` | `model` | `feature.product.domain.valueobject` |
| `ProductRepository` | `repository` | `feature.product.persistence.repository` |

Na raiz de fontes `src/main/java`, a classe `Price` fica em `src/main/java/com/example/catalog/feature/product/domain/valueobject/Price.java` e declara `package com.example.catalog.feature.product.domain.valueobject;`. Se `Product` usava `Price` sem import por estarem juntas em `model`, agora precisa importar o novo tipo. Uma classe `OrderController` no antigo pacote `controller` continua onde está.

## Como resolver nomes ambíguos

- **ProductMapper** que converte o resultado para JSON da API pertence a `api.rest.v1.mapper`. Se transforma uma linha do banco em objeto, use `persistence.mapper`.
- **ProductCreated** como fato de negócio pertence a `domain.event`. A representação publicada no Kafka pertence a `messaging.kafka.contract`. Classifique os tipos existentes sem duplicá-los por convenção.
- **ProductWebhook** que recebe notificações pertence a `api.webhook`. Se envia notificações para outro sistema, use `client.webhook`.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Declarações de pacote, nomes e imports | [Java Language Specification, capítulo 7](https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html) |
| Acesso entre classes de pacotes diferentes | [Java Language Specification, seção 6.6](https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.6) |
