---
name: java-package-conventions
description: >-
  Exclusiva para Java. Use para organizar pacotes, decidir onde colocar uma classe
  ou converter a estrutura de pacotes por funcionalidade, camadas, arquitetura
  hexagonal (ports and adapters), Clean Architecture, Onion, Vertical Slice,
  contexto DDD ou componente modular.
  Não use para escolher a arquitetura do sistema, dividir módulos de build ou
  implementar novas abstrações.
metadata:
  version: "1.1.0"
  author: "wesleyosantos91"
---

# Organização de pacotes Java

## Escopo

Trabalhe somente com a classe, o conjunto de arquivos ou a funcionalidade indicada. Preserve a raiz Java, o módulo, os diretórios de fontes e o comportamento. Uma pergunta sobre localização ou uma revisão pede uma resposta em texto. Mova arquivos apenas quando o pedido incluir a alteração.

## Identifique a convenção

1. Identifique a raiz de fontes e o pacote base pelas declarações `package`, pela classe de inicialização e pelas classes vizinhas. Sem projeto disponível, use `<base>` na proposta.
2. Para uma conversão, siga o padrão de destino solicitado e registre divergências com regras locais. Para localizar ou revisar uma classe, siga as convenções documentadas e os exemplos do módulo. Se não houver padrão nem preferência, proponha a organização por funcionalidade e indique a suposição.
3. Identifique o dono do conceito e a responsabilidade real do tipo. Leia quem o chama, o que ele implementa e de quais tipos depende. `ProductRepository` pode ser um contrato interno ou uma implementação de acesso a dados.
4. Consulte apenas o mapa pertinente. Os nomes dos pacotes são exemplos adaptáveis. Preserve a nomenclatura local e evite repetir o nome do contexto ou da funcionalidade já presente na base.

| Convenção solicitada ou observada | Critério de localização | Mapa |
| --- | --- | --- |
| Package by Feature | Agrupe pelo assunto de negócio e depois pela responsabilidade | [Funcionalidade](references/package-map.md) |
| Package by Layer | Agrupe primeiro pela responsabilidade técnica, como `controller` ou `service` | [Camadas](references/grouping.md#camadas) |
| Hexagonal | Diferencie quem inicia a interação, a porta e o adaptador que a atende | [Portas e adaptadores](references/core-boundaries.md#hexagonal) |
| Clean Architecture | Separe entidades, casos de uso, adaptadores de interface e detalhes externos | [Clean Architecture](references/core-boundaries.md#clean-architecture) |
| Onion Architecture | Localize o modelo de domínio, seus serviços, a coordenação e a infraestrutura | [Onion Architecture](references/core-boundaries.md#onion-architecture) |
| Vertical Slice | Agrupe o que muda junto em uma operação, como criar ou consultar produto | [Fatias verticais](references/grouping.md#vertical-slice) |
| DDD por contexto delimitado | Identifique em qual contexto o conceito tem aquele significado | [Contexto delimitado](references/grouping.md#ddd-por-contexto) |
| Package by Component | Diferencie o contrato exposto pelo componente de sua implementação interna | [Componente modular](references/grouping.md#componente-modular) |

Os critérios podem coexistir. Em “hexagonal por funcionalidade”, mantenha a raiz da funcionalidade e aplique as divisões internas da hexagonal. Se o projeto já usa `feature.product`, o adaptador HTTP pode ficar em `feature.product.adapter.in.web`. Evite empilhar os nomes de padrões no caminho.

Mostre apenas pacotes com classes no escopo. Não crie interfaces, casos de uso, adaptadores ou pastas vazias para completar um modelo. Se faltar um dado que mude o destino, pergunte apenas por ele. Preserve a classe de inicialização e as configurações do projeto.

Se o serviço chama diretamente um repositório concreto, mover o repositório para `adapter.out.persistence` mantém essa dependência. Registre a limitação sem extrair uma porta. Não declare conformidade com uma arquitetura apenas pela árvore de pacotes.

## Ao converter pacotes existentes

- Mapeie cada classe de origem para o destino antes de mover. Confira colisões de nomes, acessos com visibilidade de pacote e referências pelo nome qualificado. Membros com acesso de pacote não ficam acessíveis em um subpacote.
- Mova os arquivos dentro da mesma raiz de fontes. Alinhe o caminho e a declaração `package`. Atualize as referências necessárias, inclusive imports estáticos, tipos antes acessíveis no mesmo pacote e testes afetados.
- Se o movimento quebrar um acesso, uma API pública ou uma configuração fora do escopo, descreva o impedimento e a alternativa mínima. Evite ampliar a visibilidade de membros ou deslocar outras classes silenciosamente.
- Preserve nomes de classes, métodos e contratos. Se uma classe mistura responsabilidades, registre a ambiguidade sem reescrevê-la.
- Confira o diff, procure referências obsoletas aos nomes anteriores e execute a compilação e os testes pertinentes disponíveis no módulo.

## Resultado

Para uma classe, informe o pacote completo, o caminho e o motivo. Para várias, mostre a árvore mínima ou uma tabela com classe, pacote atual e destino. Ao comparar padrões, use as mesmas classes para evidenciar as diferenças. Em uma conversão, distinga movimentos realizados, pendências e verificações executadas. Em uma revisão, indique o arquivo e a correção sugerida sem editar.
