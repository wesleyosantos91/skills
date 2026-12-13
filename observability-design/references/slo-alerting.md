# SLI, SLO, error budget e alertas por burn rate

Fonte principal: Google SRE Workbook, capítulos "Implementing SLOs" e "Alerting on SLOs" (https://sre.google/workbook/alerting-on-slos/). Os valores abaixo são as recomendações desse capítulo para janela de SLO de 30 dias; são recomendação, não norma: ajuste e registre.

## Definições

| Termo | Fórmula ou regra |
| --- | --- |
| SLI | `eventos bons / eventos válidos`, medido o mais perto possível do usuário |
| SLO | Meta do SLI numa janela (por exemplo, 99,9% em 30 dias) |
| Error budget | `1 − SLO` (99,9% → 0,1% dos eventos podem falhar na janela) |
| Burn rate | `taxa de erro observada / (1 − SLO)`; 1 consome o budget exatamente no fim da janela |
| Tempo até esgotar | `janela / burn rate` (burn 14,4 em 30 dias → cerca de 2 dias) |

Escolha do SLI:
- **Disponibilidade:** respostas sem erro do servidor. Não conte `4xx` do cliente como falha, exceto `429` causado pelo próprio serviço.
- **Latência:** fração de requisições abaixo de um limite (por exemplo, `< 300 ms`), não média. Percentil de histograma agregado exige buckets compatíveis.
- **Mensageria e jobs:** fração processada com sucesso dentro do prazo (frescor), ou idade da mensagem mais antiga.
- Exclua tráfego sintético e interno da população, e documente a exclusão.

## Alertas multijanela e multitaxa (SRE Workbook)

| Severidade | Budget consumido | Janela longa | Janela curta | Burn rate |
| --- | --- | --- | --- | --- |
| Página | 2% | 1 h | 5 min | 14,4 |
| Página | 5% | 6 h | 30 min | 6 |
| Ticket | 10% | 3 dias | 6 h | 1 |

Condição de disparo: burn rate acima do limite **nas duas janelas** (a longa dá significância; a curta faz o alerta parar logo depois da recuperação). Exemplo para SLO de 99,9%, linha de página rápida: `erro(1h) > 14,4 × 0,001 E erro(5m) > 14,4 × 0,001`.

Tráfego baixo (poucos eventos por hora) gera alerta ruidoso: agregue jornadas, use tráfego sintético ou aceite janelas maiores, e registre a decisão.

## Regras

- O alerta de página responde a sintoma do usuário (SLO), não a causa (CPU, uma instância caída). Causas viram dashboard ou ticket.
- Cada alerta tem dono, runbook e ação esperada; alerta sem ação é removido ou rebaixado.
- Política de error budget acordada: o que acontece quando o budget acaba (por exemplo, priorizar confiabilidade).
- SLO interno mais rígido que o SLA contratual, quando houver SLA.

## Convenções de nomes de telemetria (OpenTelemetry)

Quando o projeto usa OpenTelemetry, use as convenções semânticas, que têm nomes e unidades padronizados; métricas estáveis não mudam de nome.

| Sinal | Nome e atributos (semconv) |
| --- | --- |
| Duração de requisição HTTP no servidor | `http.server.request.duration` (histograma, segundos) com `http.request.method`, `http.route`, `http.response.status_code`, `error.type` |
| Duração de requisição HTTP no cliente | `http.client.request.duration` |
| Mensageria | Namespace `messaging.*` (por exemplo, `messaging.system`, `messaging.destination.name`) |
| Banco | Namespace `db.*` (por exemplo, `db.system.name`, `db.operation.name`) |
| Correlação em log | `trace_id` e `span_id` no registro, conforme o modelo de logs do OpenTelemetry |

Micrometer (Spring Boot) tem nomes próprios (`http.server.requests`); não misture as duas convenções no mesmo backend sem mapeamento. Confira a estabilidade de cada convenção (stable, development) na página dela.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| SLO, error budget, alertas por burn rate | Google SRE Workbook: https://sre.google/workbook/implementing-slos/ e https://sre.google/workbook/alerting-on-slos/ |
| Nomes, unidades e estabilidade de métricas e atributos | OpenTelemetry Semantic Conventions: https://opentelemetry.io/docs/specs/semconv/ |
| Propagação de contexto | W3C Trace Context: https://www.w3.org/TR/trace-context/ |
| Modelo de logs e correlação | https://opentelemetry.io/docs/specs/otel/logs/ |
| Micrometer e Actuator | https://docs.micrometer.io/micrometer/reference/ e https://docs.spring.io/spring-boot/reference/actuator/ |
