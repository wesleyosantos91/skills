# Dados e fluxos distribuídos

Separe três perguntas. Como publicar uma mudança confirmada? Como concluir uma operação que atravessa vários donos? Como responder a uma consulta que combina dados? Cada pergunta exige uma análise própria. Fontes consultadas em 14/12/2026.

## Gravar e publicar

**Transactional Outbox.** Se a falha entre gravar um estado e emitir uma mensagem deixa os sistemas divergentes, avalie persistir o estado e a intenção de publicação na mesma transação local. Um publicador posterior envia o evento. A [AWS detalha as janelas de falha e a possibilidade de duplicação](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html).

| Interrupção simulada | O que verificar |
| --- | --- |
| A transação local foi revertida | O publicador não encontra um evento confirmado para a operação abortada. |
| O processo caiu após o commit e antes do envio | A intenção permanece recuperável. Monitore quantidade e idade dos eventos pendentes. |
| O envio ocorreu, mas o publicador caiu antes de marcar o sucesso | A nova tentativa pode duplicar a mensagem. O consumidor reconhece a identidade do evento e preserva um único efeito de negócio. |
| O consumidor gravou o efeito e perdeu a confirmação ao broker | A reentrega não refaz o efeito. Confira o resultado persistido e o mecanismo de deduplicação. |

**Como publicar.** Compare a consulta periódica à tabela de saída (*Polling Publisher*) com a captura de mudanças (*Change Data Capture*, CDC) descritas pela [AWS nas opções de implementação](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html). Na consulta periódica, meça atraso e carga de varredura. Na captura, verifique a posição de retomada e a retenção do fluxo. Uma mudança de linha só representa um evento de negócio se houver um contrato para essa conversão.

**Idempotent Consumer.** Defina o identificador estável do evento, o escopo da deduplicação por consumidor e a ordem exigida por entidade. Quando o efeito for local, considere registrar o identificador processado e a alteração juntos. Para um efeito externo, verifique o contrato de [idempotência do destinatário](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_prevent_interaction_failure_idempotent.html) ou a possibilidade de consultar e reconciliar o resultado. Um registro local isolado não torna atômica uma chamada externa.

**Como combinar.** Se a reserva foi confirmada e só falta avisar o cliente, a Outbox torna a intenção de notificar recuperável e o consumidor idempotente trata a reentrega. Introduzir uma Saga só se justifica se houver etapas de negócio em outros serviços que precisem de coordenação e recuperação.

## Concluir uma operação em vários serviços

Use [Saga](https://learn.microsoft.com/en-us/azure/architecture/patterns/saga) quando serviços autônomos confirmam transações locais e o negócio admite estados intermediários. Se a regra exigir visibilidade atômica e imediata de todas as etapas, verifique primeiro se uma única fronteira transacional pode protegê-la. Uma saga não oferece isolamento global automático.

| Coordenação | Quando faz sentido | Responsabilidade que precisa ficar explícita |
| --- | --- | --- |
| Coreografia | Poucas reações independentes a eventos, com fluxo fácil de acompanhar | Quem detecta a ausência do próximo evento, impede ciclos e inicia a compensação? |
| Orquestração | Vários passos, prazos, bifurcações ou compensações dependentes da ordem | Onde fica o estado do coordenador? Como ele retoma após uma queda e trata respostas atrasadas? |

**Exemplo hipotético de reserva com benefício.** Uma vaga pode ser retida e um benefício pode ser bloqueado temporariamente. O negócio considera a emissão do ingresso o ponto irreversível. Depois disso, as demais etapas precisam chegar a um estado final.

| Etapa | Dono e evidência | Falha ou resultado desconhecido |
| --- | --- | --- |
| Reter vaga | Disponibilidade registra a retenção pelo identificador da operação | Sem vaga, encerre. Se a resposta se perder, consulte a retenção antes de repetir. |
| Bloquear benefício | Benefícios registra o bloqueio vinculado à reserva | Na recusa definitiva, libere a retenção. Se o bloqueio estiver incerto, consulte o dono. |
| Emitir ingresso | Emissão confirma um ingresso único para a reserva | Se a emissão falhou definitivamente antes do ponto irreversível, desfaça o bloqueio e libere a vaga. Se houve timeout, reconcilie antes de compensar. |
| Consolidar a reserva | Cada dono confirma o uso da vaga e do benefício | Depois da emissão, retome as confirmações de maneira idempotente. Encaminhe divergências persistentes para tratamento operacional. |

Verifique se as retenções continuam válidas durante a emissão e a recuperação. Se puderem expirar nesse intervalo, o desenho ainda permite vender uma vaga liberada. Exija uma regra de transição que impeça o conflito antes de recomendar a sequência. Para cada compensação, defina a ação de negócio, o dono, como lidar com repetição e o que fazer se ela própria falhar. Compensar não apaga o histórico.

## Ler dados de vários donos

| Padrão | Problema que resolve | Custo e teste decisivo |
| --- | --- | --- |
| [API Composition](https://docs.aws.amazon.com/prescriptive-guidance/latest/modernization-data-persistence/api-composition.html) | Uma consulta pequena precisa combinar respostas dos donos em tempo de execução | Meça chamadas, volume e latência com um serviço lento. Declare se resposta parcial é válida. As respostas não formam automaticamente um retrato do mesmo instante. |
| [CQRS](https://learn.microsoft.com/en-us/azure/architecture/patterns/cqrs) | Leitura e escrita precisam de modelos diferentes | Podem usar o mesmo banco. Se existir projeção assíncrona, teste atraso, eventos repetidos e reconstrução. Especifique o que o autor da escrita pode ler imediatamente. |
| [Event Sourcing](https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing) | O histórico ordenado de alterações é a fonte de verdade usada para reconstruir estado | Exija estratégia de concorrência, evolução dos eventos e replay sem repetir efeitos externos. Para simples auditoria, compare com manter o estado atual e um histórico separado. |

Um fluxo de eventos de integração pode coexistir com um banco de estado atual. A existência de eventos, de uma fila ou de uma outbox não implica Event Sourcing. CQRS também pode ser adotado sem Event Sourcing.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte técnica |
| --- | --- |
| Como coordenar transações locais e tratar compensações? | [microservices.io, Saga](https://microservices.io/patterns/data/saga.html) |
| Por que uma publicação recuperável ainda pode gerar duplicatas? | [microservices.io, Transactional Outbox](https://microservices.io/patterns/data/transactional-outbox.html) e [Idempotent Consumer](https://microservices.io/patterns/communication-style/idempotent-consumer.html) |
| Publicação e reentrega após gravação local | [AWS Prescriptive Guidance, Transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) |
| Compensações, ponto irreversível e isolamento | [Azure Architecture Center, Saga](https://learn.microsoft.com/en-us/azure/architecture/patterns/saga) |
| Consultas e projeções | [AWS Prescriptive Guidance, API composition](https://docs.aws.amazon.com/prescriptive-guidance/latest/modernization-data-persistence/api-composition.html) e [Azure Architecture Center, CQRS](https://learn.microsoft.com/en-us/azure/architecture/patterns/cqrs) |
