# Diagramas C4

| Nível | Mostra | Para quem | Quando criar |
| --- | --- | --- | --- |
| 1 Contexto | Sistema como caixa preta, pessoas e sistemas externos | Todos | Sempre |
| 2 Container | Aplicações, bancos, filas e brokers dentro do sistema, com tecnologia e protocolo | Dev, Ops, arquitetura | Sempre |
| 3 Componente | Componentes internos de um container | Time do container | Só quando o container é complexo |
| 4 Código | Classes e interfaces | Desenvolvedor | Raramente; gere a partir do código |

## Regras

- Cada elemento tem nome, responsabilidade em uma frase e, a partir do nível 2, a tecnologia.
- Cada relação tem verbo e, a partir do nível 2, protocolo (HTTPS, gRPC, Kafka, SQL).
- Diagrama reflete o que existe ou o que foi decidido; proposta não aprovada é rotulada como tal.
- Prefira Mermaid (renderiza no GitHub) ou Structurizr DSL se o projeto já usar.
- Guarde o diagrama junto do documento de arquitetura do projeto, não dentro da Skill.

## Contexto (Mermaid)

```mermaid
C4Context
    title Contexto — Order System
    Person(customer, "Cliente", "Faz pedidos pela web")
    System(orders, "Order System", "Ciclo de vida do pedido")
    System_Ext(payments, "Payment Gateway", "Processa pagamentos")
    Rel(customer, orders, "Faz pedidos", "HTTPS")
    Rel(orders, payments, "Cobra", "HTTPS")
```

## Container (Mermaid)

```mermaid
C4Container
    title Containers — Order System
    Person(customer, "Cliente")
    System_Boundary(b, "Order System") {
        Container(api, "Order API", "Java, Spring Boot", "Regras do pedido")
        ContainerDb(db, "Orders DB", "PostgreSQL", "Pedidos e itens")
        ContainerQueue(topic, "order-events", "Kafka", "Eventos do pedido")
    }
    Rel(customer, api, "Usa", "HTTPS/JSON")
    Rel(api, db, "Lê e grava", "JDBC")
    Rel(api, topic, "Publica", "Kafka/Avro")
```

Fluxos dinâmicos (sequência de chamadas, compensações) ficam melhor em `sequenceDiagram` do Mermaid do que em C4.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Notação e níveis do C4 | https://c4model.com/ |
| Sintaxe C4 no Mermaid | https://mermaid.js.org/syntax/c4.html |
| Structurizr DSL | https://docs.structurizr.com/dsl |
