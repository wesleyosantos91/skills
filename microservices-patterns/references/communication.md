# Comunicação e isolamento de falhas

Comece pelo prazo do cliente e pelo efeito esperado. Se a operação pode terminar depois da resposta, defina como o cliente acompanha o resultado. Se precisa terminar na chamada, estabeleça quanto tempo pode ser gasto nas dependências. Fontes consultadas em 14/12/2026.

## Acesso e composição

| Problema | Padrão candidato | Limite e verificação |
| --- | --- | --- |
| O cliente precisa de um ponto de entrada para serviços diferentes | [API Gateway com roteamento](https://learn.microsoft.com/en-us/azure/architecture/patterns/gateway-routing) | Roteie pelo contrato publicado. Verifique disponibilidade do gateway, autorização no destino e compatibilidade de rotas. Evite concentrar regras de negócio nele. |
| Várias APIs repetem a mesma política de entrada | [Gateway Offloading](https://learn.microsoft.com/en-us/azure/architecture/patterns/gateway-offloading) | Identifique qual função será centralizada e quais decisões continuam no serviço. Verifique o que acontece com chamadas internas que não passam pelo gateway. |
| Uma tela exige várias chamadas remotas | [Gateway Aggregation](https://learn.microsoft.com/en-us/azure/architecture/patterns/gateway-aggregation) | Explique o resultado se uma fonte obrigatória atrasar. Defina quais partes opcionais podem faltar. Uma falha de autorização não deve produzir uma resposta com dados indevidos. |
| Aplicativos têm necessidades de dados ou ciclos de evolução divergentes | [Backends for Frontends](https://learn.microsoft.com/en-us/azure/architecture/patterns/backends-for-frontends) | Separe a adaptação por cliente quando a diferença compensar o custo de operação e duplicação. Para clientes semelhantes, compare uma API comum. |
| Instâncias mudam de endereço durante escalonamento | Descoberta de serviços oferecida pela plataforma | Confira o mecanismo existente antes de adotar um registro adicional. Em Kubernetes, [DNS para Services](https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/) oferece nomes para descoberta. Teste a substituição de instâncias. |

Se a maior dificuldade for recompor a mesma consulta cara em todas as chamadas, compare a agregação em tempo de execução com uma projeção de leitura. Para o cliente, explicite a diferença entre “dado ausente”, “fonte indisponível” e “dado ainda não atualizado”.

## Escolha a interação

A [orientação de comunicação entre serviços da Microsoft](https://learn.microsoft.com/en-us/azure/architecture/microservices/design/interservice-communication) discute acoplamento temporal, latência e custo operacional. Use o efeito desejado para distinguir as opções.

| Necessidade | Opção | Falha que precisa de resposta |
| --- | --- | --- |
| Obter uma decisão imediata de outro serviço | Chamada direta com prazo limitado | Se a resposta se perder, o chamador sabe se o efeito ocorreu? |
| Aceitar trabalho demorado e expor andamento | [Asynchronous Request-Reply](https://learn.microsoft.com/en-us/azure/architecture/patterns/asynchronous-request-reply) | Como recuperar a mesma operação após uma perda de resposta? [HTTP 202](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.3) indica aceite e deixa a conclusão em aberto. |
| Absorver um pico temporário | [Queue-Based Load Leveling](https://learn.microsoft.com/en-us/azure/architecture/patterns/queue-based-load-leveling) | A capacidade de conclusão excede a taxa normal de entrada? Se a sobrecarga for sustentada, o atraso pode crescer sem limite. |
| Priorizar confirmações urgentes durante um lote de tarefas secundárias | [Priority Queue](https://learn.microsoft.com/en-us/azure/architecture/patterns/priority-queue) | Com urgências contínuas, as outras tarefas ainda terminam no prazo? Meça a idade por classe e compare com reservar capacidade para cada uma. |
| Enviar um anexo que ultrapassa o limite da mensagem | [Claim Check](https://learn.microsoft.com/en-us/azure/architecture/patterns/claim-check) | Guarde o conteúdo fora da fila e publique uma referência. Quem autoriza a leitura, remove anexos órfãos e garante disponibilidade durante reentregas? |
| Distribuir o trabalho de uma fila entre instâncias | [Competing Consumers](https://learn.microsoft.com/en-us/azure/architecture/patterns/competing-consumers) | Reentregas e processamento paralelo podem afetar duplicação e ordem. Confira a chave de ordenação e o destino de mensagens que falham repetidamente. |
| Vários interessados precisam reagir ao mesmo fato | [Publisher-Subscriber](https://learn.microsoft.com/en-us/azure/architecture/patterns/publisher-subscriber) | Cada assinatura precisa de política para atraso, repetição e evolução do contrato. Verifique como um assinante retorna após uma interrupção. |

**Exemplo hipotético.** Após a confirmação de uma reserva, notificações e análise de ocupação precisam receber o mesmo fato. Use assinaturas independentes. Dentro da assinatura de notificações, consumidores concorrentes podem dividir o envio. Se as duas funções competirem pela mesma mensagem em uma única fila, uma delas pode deixar de executar.

**Contraexemplo.** Se o evento carrega o PDF do ingresso, pergunte primeiro se os consumidores precisam do arquivo. Quando basta o identificador da reserva, reduza o evento. Se o PDF for necessário e exceder o limite do broker, avalie Claim Check. Simule uma queda entre gravar o arquivo e publicar a referência, depois uma reentrega no fim da janela de retenção.

## Limite o impacto de dependências lentas

- **Timeout e repetição.** Distribua o prazo total entre chamadas e esperas. Diante de uma falha transitória, verifique se é seguro repetir. A [RFC 9110, seção 9.2.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2) restringe repetições automáticas de operações HTTP não idempotentes. Se o resultado for incerto, procure a operação anterior ou confirme a garantia de idempotência antes de reenviar.
- **Retry com backoff.** Defina qual camada repete, o máximo de tentativas incluindo a primeira, o tempo total e a espera com variação aleatória. Três camadas com três tentativas cada podem gerar até 27 chamadas finais por solicitação. A [AWS aborda falhas transitórias](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/retry-backoff.html) e o [Google SRE orienta limitar o volume de repetições](https://sre.google/sre-book/addressing-cascading-failures/).
- **Circuit Breaker.** Para uma dependência que falha de forma persistente, defina quais erros contam, como interromper temporariamente as chamadas e como testar a recuperação com tráfego limitado. Siga o [padrão da Microsoft](https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker). O circuito não resolve o resultado desconhecido das solicitações anteriores.
- **Bulkhead.** [Isole recursos](https://learn.microsoft.com/en-us/azure/architecture/patterns/bulkhead) quando um fluxo puder esgotar a capacidade de outro. Identifique o recurso realmente compartilhado, como conexões ou vagas de execução. Meça o custo de manter capacidade separada.
- **Observação.** Acompanhe tentativas por operação, tempo restante, saturação, idade da fila e operações pendentes. Use [propagação de contexto do OpenTelemetry](https://opentelemetry.io/docs/concepts/context-propagation/) para correlacionar chamadas quando disponível. Mantenha a identidade da operação de negócio separada da identidade do trace.

**Teste proposto.** Atrase uma dependência opcional e mantenha tráfego no fluxo essencial. Compare a latência, a taxa de sucesso e os recursos consumidos pelos dois fluxos com a linha de base. Depois recupere a dependência e observe se as repetições atrasam a normalização. Use os limites acordados pelo projeto.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte técnica |
| --- | --- |
| Quando separar o gateway por tipo de cliente? | [microservices.io, API Gateway e Backends for Frontends](https://microservices.io/patterns/apigateway.html) |
| Roteamento, composição e integração | [Azure Architecture Center, Design patterns for microservices](https://learn.microsoft.com/en-us/azure/architecture/microservices/design/patterns) |
| Tamanho, prioridade ou distribuição de mensagens | [Azure Architecture Center, catálogo de padrões](https://learn.microsoft.com/en-us/azure/architecture/patterns/) |
| Chamadas síncronas, mensagens e falhas parciais | [Azure Architecture Center, Interservice communication](https://learn.microsoft.com/en-us/azure/architecture/microservices/design/interservice-communication) |
| Orçamento de tentativas e saturação | [Google SRE, Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/) |
