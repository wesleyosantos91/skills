# Pacotes Java em Hexagonal, Clean e Onion

Os exemplos mantêm a funcionalidade `product` dentro de `com.example.catalog`. Os caminhos da tabela são relativos a essa base. Se o projeto já tem uma raiz como `feature.product`, substitua o primeiro segmento `product` por ela.

## Mesmo cadastro, três organizações

O exemplo considera um controller REST, uma entrada HTTP, um serviço que coordena o cadastro, dois tipos de negócio e um repositório concreto. As duas últimas linhas mostram como localizar interfaces **quando já existem**.

| Tipo e responsabilidade | Hexagonal | Clean Architecture | Onion Architecture |
| --- | --- | --- | --- |
| `ProductController` recebe HTTP | `product.adapter.in.web` | `product.adapter.controller` | `product.presentation.rest` |
| `CreateProductRequest` representa o corpo HTTP | `product.adapter.in.web.request` | `product.adapter.controller.request` | `product.presentation.rest.request` |
| `ProductService` coordena exclusivamente o cadastro | `product.application.service` | `product.usecase.create` | `product.application.service` |
| `Product` é uma entidade de negócio | `product.domain.entity` | `product.entity` | `product.domain.model` |
| `Price` é um objeto de valor | `product.domain.valueobject` | `product.entity.valueobject` | `product.domain.model` |
| `ProductRepository` executa SQL e mapeia resultados | `product.adapter.out.persistence` | `product.adapter.persistence` | `product.infrastructure.persistence` |
| `CreateProduct` declara a operação de entrada | `product.application.port.in` | `product.usecase.create` | `product.application.contract` |
| `ProductStore` declara o acesso exigido pela aplicação | `product.application.port.out` | `product.usecase.gateway` | `product.application.contract` |

Os nomes representam uma escolha de organização Java. Confira as dependências antes de atribuir uma função arquitetural a uma classe. Mover arquivos e atualizar imports preserva as dependências entre tipos.

## Hexagonal

Identifique **quem inicia a conversa**. Entrada e saída são relativas à aplicação, independentemente de quem envia o primeiro byte ou recebe a resposta.

- **Entrada.** O controller, o consumidor Kafka e a tarefa agendada iniciam operações. Exemplos de destinos são `product.adapter.in.web`, `product.adapter.in.kafka` e `product.adapter.in.scheduler`. A interface que descreve uma operação oferecida pela aplicação pertence a `product.application.port.in`.
- **Saída.** A aplicação solicita armazenamento, consulta externa ou publicação de mensagens por um contrato em `product.application.port.out`. As implementações ficam em `product.adapter.out.persistence`, `product.adapter.out.http` ou `product.adapter.out.kafka`.
- **Núcleo.** Separe a coordenação em `product.application.service` das regras de negócio em `product.domain`. Preserve contratos que o projeto atribui explicitamente ao domínio.

Se `ProductRepository` for uma interface que expressa a necessidade da aplicação, use o destino da porta de saída. Uma interface vinculada a uma biblioteca de persistência pode ser detalhe do adaptador. Confira os tipos da assinatura e as interfaces estendidas.

## Clean Architecture

Localize cada classe pela regra de negócio que possui ou pelo formato que traduz. Verifique se as dependências de código apontam para as políticas internas.

- `product.entity` contém regras e objetos de negócio que independem da operação de cadastro.
- `product.usecase.create` reúne o caso de uso, suas entradas e suas saídas próprias. Uma interface de apresentação exigida por esse caso de uso pode ficar junto dele. Contratos de acesso usados por mais de uma operação podem ficar em `product.usecase.gateway`.
- `product.adapter.controller` converte transporte em entrada do caso de uso. Se existir um presenter que transforma a saída em resposta HTTP, use `product.adapter.presenter`. O mapeamento entre dados persistidos e objetos internos fica em `product.adapter.persistence`.
- A configuração concreta de bibliotecas, quando já existir e pertencer à funcionalidade, pode ficar em `product.infrastructure.configuration`. Preserve a inicialização global onde está.

Se `CreateProductRequest` contém anotações HTTP e o serviço depende dela, registre a dependência externa. Uma mudança de pacote por si só mantém esse acoplamento. Não extraia outro DTO durante a reorganização.

## Onion Architecture

Parta do modelo de domínio e identifique qual parte do código precisa de cada contrato.

- `product.domain.model` contém entidades e objetos de valor. Uma política que combina objetos de negócio sem coordenar I/O pode ficar em `product.domain.service`.
- `product.application.service` coordena a operação. Uma abstração necessária somente a essa coordenação fica em `product.application.contract`. Se um contrato de repositório pertencer ao domínio, preserve essa propriedade em `product.domain.repository`.
- Na periferia, `product.presentation.rest` recebe requisições e `product.infrastructure.persistence` implementa o acesso ao banco. Uma integração HTTP de saída pode ficar em `product.infrastructure.client`.

Um `ProductService` que apenas calcula uma política de preço pode ser um serviço de domínio. Se busca o produto, aplica a política e grava o resultado, a coordenação pertence à aplicação. Classifique pela operação que o tipo executa.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte original |
| --- | --- |
| Direção das interações e papéis das portas | [Hexagonal Architecture, Alistair Cockburn](https://alistair.cockburn.us/hexagonal-architecture) |
| Dependências entre entidades, casos de uso e adaptadores | [The Clean Architecture, Robert C. Martin](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html) |
| Propriedade dos contratos e relação entre núcleo e infraestrutura | [The Onion Architecture, Jeffrey Palermo](https://jeffreypalermo.com/2008/07/the-onion-architecture-part-1/) |
