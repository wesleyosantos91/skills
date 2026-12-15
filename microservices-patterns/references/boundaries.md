# Fronteiras, propriedade dos dados e migração

Use quando a dúvida for separar serviços, identificar donos dos dados ou migrar um fluxo do legado. Os critérios abaixo orientam a análise. Fontes consultadas em 14/12/2026.

## Encontre uma fronteira de negócio

Comece por uma operação concreta. Para cada etapa, registre a capacidade atendida, o vocabulário, a regra protegida, os dados modificados, a equipe responsável e a frequência de mudança. A [análise de domínio da Microsoft](https://learn.microsoft.com/en-us/azure/architecture/microservices/model/domain-analysis) ajuda a identificar contextos delimitados. Trate o contexto como candidato a fronteira e valide a divisão com exemplos reais.

| Sinal | Hipótese a investigar | Verificação |
| --- | --- | --- |
| Uma parte precisa mudar, escalar ou entrar em produção de forma independente | Extrair uma capacidade de negócio pode compensar o custo operacional | Simule uma alteração de contrato com consumidores na versão anterior. Identifique o que ainda exige implantação conjunta. |
| As duas partes se chamam repetidamente para concluir uma única ação | A divisão pode ter separado dados e comportamento que precisam ficar juntos | Conte chamadas por operação, dados transferidos e falhas parciais. Compare com um único módulo. |
| A regra exige uma decisão atômica sobre os mesmos dados | Um único dono transacional pode reduzir risco | Simule duas operações simultâneas e uma falha entre gravações. Identifique quem pode impedir o estado inválido. |
| Cada entidade ou tabela virou um serviço | A divisão pode refletir o esquema físico em vez da capacidade atendida | Percorra uma jornada do cliente. Verifique se as partes têm comportamento, evolução e recuperação independentes. |

Essas verificações adaptam os critérios de [identificação de fronteiras da Microsoft](https://learn.microsoft.com/en-us/azure/architecture/microservices/model/microservice-boundaries). Se a única necessidade for organizar o código, avalie manter os módulos no mesmo processo. Não crie uma fronteira de rede para satisfazer uma convenção de nomes.

## Database per Service

Para cada dado, identifique quem aceita comandos, qual regra valida a escrita e como terceiros obtêm o resultado. O padrão [Database per Service da AWS](https://docs.aws.amazon.com/prescriptive-guidance/latest/modernization-data-persistence/database-per-service.html) dá a cada serviço o controle do acesso aos próprios dados. A [orientação de dados da Microsoft](https://learn.microsoft.com/en-us/azure/architecture/microservices/design/data-considerations) distingue propriedade lógica e servidor físico.

- **Contrato de acesso.** O consumidor consulta uma interface do dono ou usa uma cópia derivada de eventos. Se fizer uma consulta direta à tabela de outro serviço, registre o acoplamento ao esquema e às permissões.
- **Isolamento.** Serviços podem compartilhar um servidor físico com dados e permissões separados. Verifique se uma falha ou um pico em um deles esgota recursos compartilhados.
- **Custo.** Identifique consultas que perderiam uma junção local, regras que cruzariam transações e cópias que precisariam de reconciliação. Se esses custos inviabilizarem o fluxo, reavalie a separação.

**Exemplo hipotético.** Em um sistema de reservas, o serviço de disponibilidade pode controlar o número de vagas e as reservas ativas da mesma sessão. O catálogo pode guardar uma estimativa para exibição. Se o catálogo mostrar a última vaga depois de ela ser reservada, somente o dono da disponibilidade decide se outra reserva pode ser aceita.

## Extraia uma operação por vez

| Padrão | Quando usar | Como verificar o recorte |
| --- | --- | --- |
| [Strangler Fig](https://learn.microsoft.com/en-us/azure/architecture/patterns/strangler-fig) | O legado precisa continuar atendendo enquanto uma capacidade migra gradualmente | Defina qual tráfego vai para cada versão, quem grava em cada fase e como reconhecer pedidos em andamento no corte. |
| [Anti-Corruption Layer](https://learn.microsoft.com/en-us/azure/architecture/patterns/anti-corruption-layer) | Os dois sistemas dão significados diferentes a estados, unidades, identificadores ou erros | Registre a tradução nos dois sentidos necessários. Teste valores sem equivalente, campos ausentes e estados desconhecidos. Evite uma camada permanente se o mapeamento for trivial. |

Ao combinar os dois, separe a decisão de **rotear** uma solicitação da decisão de **traduzir** o seu significado. Um código legado de “solicitação recebida” não deve virar “reserva confirmada” sem evidência.

Para cada fase, identifique a origem de leitura, a autoridade de escrita, o tratamento das alterações em trânsito e o critério para avançar. Antes de voltar o tráfego, confirme que a versão anterior entende e consegue recuperar as gravações novas. Se não conseguir, defina reconciliação ou correção para frente. Inclua condições para desligar o caminho antigo e retirar os acessos.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte técnica |
| --- | --- |
| Qual capacidade pode evoluir de forma independente? | [microservices.io, Decompose by Business Capability](https://microservices.io/patterns/decomposition/decompose-by-business-capability.html) |
| Como dar a cada serviço controle dos próprios dados em um banco compartilhado? | [microservices.io, Database per Service](https://microservices.io/patterns/data/database-per-service.html) |
| Contextos e dependências entre capacidades | [Azure Architecture Center, Domain analysis](https://learn.microsoft.com/en-us/azure/architecture/microservices/model/domain-analysis) |
| Consistência, cópias e armazenamento privado | [Azure Architecture Center, Data considerations](https://learn.microsoft.com/en-us/azure/architecture/microservices/design/data-considerations) |
| Coexistência com um sistema legado | [Azure Architecture Center, Strangler Fig](https://learn.microsoft.com/en-us/azure/architecture/patterns/strangler-fig) |
