# Testes de carga e de sistema

| Tipo | Pergunta | Forma |
| --- | --- | --- |
| Carga | Atende o SLO na carga esperada? | Taxa constante no nível nominal |
| Stress | Onde satura e o que esgota primeiro? | Degraus crescentes até a saturação |
| Spike | Aguenta pico súbito e se recupera? | Salto de taxa e volta |
| Soak / endurance | Há degradação com o tempo (vazamento, fragmentação)? | Horas na carga nominal |
| Escalabilidade | O throughput cresce com réplicas ou CPU? | Mesma carga por réplica, número de réplicas crescente |
| Regressão | A versão nova piorou? | Mesmo cenário em CI, comparado com a linha de base |
| Startup e warm-up | Quanto tempo até pronto e até o regime? | Tempo até o health check; latência por janela desde o início |

## Ferramentas

| Ferramenta | Observação |
| --- | --- |
| k6 | Executores de taxa de chegada (`constant-arrival-rate`, `ramping-arrival-rate`); confira `dropped_iterations` = 0 |
| Gatling | Perfis de injeção abertos (`constantUsersPerSec`, `rampUsersPerSec`, no `CoreDsl` da API Java) para modelar chegada |
| JMeter | Use thread groups com controle de taxa; cuidado com modelo fechado escondendo saturação |

Carga **aberta** (taxa de chegada independente das respostas) evita *coordinated omission*: com carga fechada, o servidor lento reduz a carga e os percentis saem otimistas.

## Métricas (colete as aplicáveis)

| Grupo | Métricas |
| --- | --- |
| Vazão | Requisições/s, eventos/s, throughput sustentado dentro do SLO |
| Latência | Média, p50, p90, p95, p99, p99.9; taxa de erro e de timeout |
| Runtime | CPU, memória do processo (RSS), taxa de alocação, pausas de GC, CPU de GC, número de threads |
| Recursos | Utilização e espera do pool de conexões, throttling de CPU |
| Mensageria | Lag do consumidor Kafka, backlog e idade da mensagem mais antiga na SQS |
| Custo | Custo por milhão de requisições ou eventos (preço oficial, região e data) |

Consumidores: meça eventos/s sustentados **sem** lag ou backlog crescente, com ordem e idempotência preservadas.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| k6 | https://grafana.com/docs/k6/latest/ |
| Gatling (modelos de injeção) | https://docs.gatling.io/reference/script/core/injection/ |
| JMeter | https://jmeter.apache.org/ |
| Medição de desempenho no Quarkus | https://quarkus.io/guides/performance-measure |
| Dependências reais em teste | https://java.testcontainers.org/ |
