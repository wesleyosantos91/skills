# Operação e evolução de serviços

Use este guia para decidir onde executar uma responsabilidade compartilhada e como identificar uma versão incompatível ou indisponível. Fontes consultadas em 14/12/2026.

## Onde fica a responsabilidade?

| Necessidade | Padrão candidato | Quando dispensar e o que testar |
| --- | --- | --- |
| Várias APIs repetem uma função de entrada, como terminar TLS ou aplicar limites de tráfego | [Gateway Offloading](https://learn.microsoft.com/en-us/azure/architecture/patterns/gateway-offloading) concentra a função no gateway. Preserve no serviço as decisões que dependem do estado de negócio. | Se o caminho atual já aplica a política, evite duplicá-la. Verifique as rotas que passam fora do gateway e o impacto da indisponibilidade dele. |
| Um cliente legado precisa de políticas de conexão para chamar dependências externas | [Ambassador](https://learn.microsoft.com/en-us/azure/architecture/patterns/ambassador) coloca um proxy junto ao cliente para intermediar chamadas de saída. | Prefira o cliente existente se ele já atende à necessidade. Meça o custo do salto adicional e conte as tentativas reais quando a dependência fica lenta. |
| Cada instância precisa de um auxiliar isolado, por exemplo, um coletor de logs | [Sidecar](https://learn.microsoft.com/en-us/azure/architecture/patterns/sidecar) empacota o auxiliar em processo ou contêiner separado que acompanha a instância. | Se o auxiliar precisa escalar independentemente, compare com um serviço separado. Meça CPU e memória por instância e observe a aplicação quando o auxiliar falha. |

**Exemplo.** Um proxy que faz chamadas por um cliente legado pode ser um Ambassador implantado como Sidecar. O primeiro termo explica a função e o segundo descreve a implantação. Um coletor local de logs pode ser apenas Sidecar. Na entrada, diferencie aplicar uma política comum, escolher o destino de uma chamada e combinar respostas de vários serviços.

## É possível atualizar os serviços separadamente?

A [orientação de desenho de APIs da Microsoft](https://learn.microsoft.com/en-us/azure/architecture/microservices/design/api-design) destaca a semântica e o versionamento dos contratos. Quando uma alteração puder quebrar consumidores que evoluem em ritmos diferentes, avalie testes de contrato orientados pelo consumidor (*Consumer-Driven Contract Tests*).

1. Liste quais consumidores ainda estão ativos e os campos, estados e erros que cada um utiliza. Considere as versões que coexistem durante uma implantação ou reversão.
2. Exercite o cliente contra as interações esperadas. Verifique as mesmas interações no provedor candidato. O [fluxo do Pact](https://docs.pact.io/getting_started/how_pact_works) exemplifica essas duas verificações.
3. Se a resposta atual traz `reservaId` e o novo provedor quer devolver apenas `id`, o contrato do consumidor antigo deve detectar a quebra. Uma opção é manter o campo anterior durante a migração e removê-lo após confirmar a saída dos clientes antigos e o fim da janela de reversão.
4. Delimite a evidência. Mesmo com contratos atendidos, o fluxo ainda precisa demonstrar que duas tentativas de reserva não ocupam a mesma vaga. Teste a regra de negócio no serviço responsável.

## O que deve acontecer quando a instância falha?

Em [Health Endpoint Monitoring](https://learn.microsoft.com/azure/architecture/patterns/health-endpoint-monitoring), escolha a reação antes de definir a verificação. A [documentação de probes do Kubernetes](https://kubernetes.io/docs/concepts/workloads/pods/probes/) distingue decisões que pedem sinais diferentes.

| Pergunta | Sinal no Kubernetes | Falha a simular |
| --- | --- | --- |
| A inicialização terminou? | `startupProbe` adia as outras verificações até ter sucesso. | Inicialização lenta dentro do limite planejado. A aplicação deve conseguir terminar de iniciar. |
| A instância consegue receber tráfego? | `readinessProbe` controla a prontidão para receber requisições de um Service. | Instância temporariamente sem capacidade. Verifique a retirada e o retorno ao tráfego. |
| Reiniciar o contêiner pode restaurar o progresso? | `livenessProbe` pode provocar reinício após falhas consecutivas, conforme a política. | Processo travado. Compare com uma dependência compartilhada lenta, para a qual reiniciar todas as instâncias pode agravar a falha. |

**Teste de degradação.** Indisponibilize uma dependência opcional em ambiente de teste. Se a consulta principal ainda puder atender ao contrato, verifique que continua disponível e que a degradação gera um sinal próprio. Meça a taxa de sucesso da jornada mesmo com todas as instâncias saudáveis.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte técnica |
| --- | --- |
| Como verificar se a API atende às expectativas de quem a consome? | [microservices.io, Service Integration Contract Test](https://microservices.io/patterns/testing/service-integration-contract-test.html) |
| Proxies, políticas e topologias de serviço | [Azure Architecture Center, padrões de microsserviços](https://learn.microsoft.com/en-us/azure/architecture/microservices/design/patterns) |
| Compatibilidade entre clientes e provedores | [Pact, testes do consumidor e verificação do provedor](https://docs.pact.io/getting_started/how_pact_works) |
| Monitoramento e ações de recuperação | [Azure Architecture Center, Health Endpoint Monitoring](https://learn.microsoft.com/azure/architecture/patterns/health-endpoint-monitoring) e [Kubernetes, probes](https://kubernetes.io/docs/concepts/workloads/pods/probes/) |
