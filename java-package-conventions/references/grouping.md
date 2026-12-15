# Pacotes Java por camada, operação, contexto ou componente

## Mesmo cadastro, quatro organizações

Cada coluna mostra uma forma de distribuir as mesmas seis classes sob `com.example.catalog`. No exemplo, o controller, a entrada HTTP e o serviço atendem somente ao cadastro. Consultas também usam o modelo e o repositório concreto. Na coluna DDD, `catalog` já identifica o contexto. Na coluna modular, `product` é o componente.

| Classe | Camadas | Vertical Slice | DDD por contexto | Componente modular |
| --- | --- | --- | --- | --- |
| `ProductController` | `controller` | `product.create` | `presentation.product` | `product.internal.web` |
| `CreateProductRequest` | `dto.request` | `product.create` | `presentation.product.request` | `product.internal.web` |
| `ProductService` | `service` | `product.create` | `application.product` | `product.internal.application` |
| `Product` | `model` | `product.domain` | `domain.product` | `product.internal.domain` |
| `Price` | `model` | `product.domain` | `domain.product` | `product.internal.domain` |
| `ProductRepository` | `repository` | `product.persistence` | `infrastructure.persistence.product` | `product.internal.persistence` |

Os nomes dos subpacotes são ilustrativos. Siga os nomes locais para responsabilidades equivalentes. Mantenha a versão da API onde a convenção do projeto já a representa.

## Camadas

Em **Package by Layer**, a primeira divisão identifica a responsabilidade técnica. Um projeto pode manter `controller.ProductController` e `controller.OrderController` juntos, ou separar cada assunto em `controller.product` e `controller.order`.

Ao converter de uma estrutura por funcionalidade, verifique se classes com o mesmo nome passariam ao mesmo pacote. Dois tipos chamados `CreateRequest` podem permanecer distintos em `dto.product` e `dto.order`, se essa subdivisão for compatível com o projeto. Não sobrescreva arquivos nem renomeie tipos sem autorização.

## Vertical Slice

A unidade de organização é uma operação observável. Por exemplo, `product.create` reúne as classes exclusivas do cadastro e `product.findbyid` reúne as da consulta por identificador. Em uma organização por funcionalidade, ambas poderiam compartilhar `feature.product.api` e `feature.product.service`.

Antes de mover um controller ou serviço, confira todas as operações dele. Se `ProductController` atender ao cadastro e à consulta, mantenha-o no pacote comum da funcionalidade ou no local atual e sinalize a limitação. Não divida a classe, não a duplique e não introduza handlers ou CQRS para formar a fatia.

## DDD por contexto

Use os contextos delimitados já reconhecidos pelo projeto. O mesmo termo pode representar conceitos distintos em cada contexto. Por exemplo, `com.example.catalog.domain.product.Product` pode descrever o item à venda, enquanto `com.example.inventory.domain.product.Product` expressa sua disponibilidade.

Identifique o dono pelas regras, pelo vocabulário e pelos consumidores do tipo. Evite unificar os dois modelos em `shared` apenas pelo nome. Dentro de um contexto, siga a organização adotada para aplicações, agregados e infraestrutura. DDD não determina uma árvore única de pacotes.

Se o contexto já usa Hexagonal, um repositório concreto pode ficar em `com.example.catalog.product.adapter.out.persistence`. Não repita `catalog` nem acrescente uma segunda divisão técnica.

## Componente modular

Em **Package by Component**, identifique o que outros componentes consomem. Por exemplo, uma fachada já existente `ProductCatalog` usada por pedidos pode ficar em `com.example.catalog.product`. Mantenha a implementação atrás dessa superfície. A API HTTP de um controller pode ser pública para clientes externos e ainda ser interna para outros componentes Java.

Em Java, o nome `internal` comunica intenção. A visibilidade real depende das declarações e das regras do projeto. Não reduza nem amplie modificadores para encaixar o desenho.

Se o projeto usa **Spring Modulith**, confira a detecção configurada. Por padrão, cada subpacote direto do pacote da aplicação representa um módulo. Com a classe principal em `com.example.catalog`, inserir `feature` antes de `product` pode fazer `feature` virar o módulo detectado. Em módulos fechados, confira os tipos públicos da raiz e as interfaces nomeadas antes de mover qualquer contrato para um subpacote. Preserve a configuração existente.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte |
| --- | --- |
| Separação entre apresentação, negócio e dados | [Presentation Domain Data Layering, Martin Fowler](https://martinfowler.com/bliki/PresentationDomainDataLayering.html) |
| Agrupamento pelo pedido que muda em conjunto | [Vertical Slice Architecture, Jimmy Bogard](https://www.jimmybogard.com/vertical-slice-architecture/) |
| Significado de um modelo dentro de um contexto | [Bounded Context, Martin Fowler](https://martinfowler.com/bliki/BoundedContext.html) |
| Detecção de módulos e interfaces nomeadas | [Fundamentos do Spring Modulith](https://docs.spring.io/spring-modulith/reference/fundamentals.html) |
| Visibilidade de tipos e membros Java | [Java Language Specification, seção 6.6](https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.6) |
