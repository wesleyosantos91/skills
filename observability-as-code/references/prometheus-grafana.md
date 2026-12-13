# Prometheus, Alertmanager e Grafana como código

Documentação oficial: regras de alerta (https://prometheus.io/docs/prometheus/latest/configuration/alerting_rules/), teste de regras (https://prometheus.io/docs/prometheus/latest/configuration/unit_testing_rules/), Alertmanager (https://prometheus.io/docs/alerting/latest/configuration/), provisioning do Grafana (https://grafana.com/docs/grafana/latest/administration/provisioning/).

## Estrutura de arquivos

```text
observability/
├── prometheus/prometheus.yml
├── prometheus/alert-rules.yml
├── alertmanager/alertmanager.yml
└── grafana/provisioning/
    ├── datasources/datasources.yaml
    └── dashboards/{dashboards.yaml, *.json}
```

## Regra de alerta

```yaml
groups:
  - name: orders.rules
    rules:
      - alert: OutboxLagHigh
        expr: max(outbox_oldest_pending_seconds) > 60
        for: 2m
        labels:
          severity: warning
          service: outbox-relay
        annotations:
          summary: "Outbox com atraso de {{ $value | humanizeDuration }}"
          description: "Evento pendente mais antigo há mais de 60 s."
          runbook_url: "<link do runbook>"
```

- `for` evita alerta por pico isolado; taxa de erro como razão de `rate(...)` em janela definida.
- Gauge lido de várias réplicas: agregue com `max`, não `sum`.
- `severity` controla o roteamento no Alertmanager; inibição de `warning` quando `critical` do mesmo alerta está ativo.

## SLO por burn rate (recording rules)

Exemplo para SLO de disponibilidade de 99,9% (budget 0,001), com as janelas do SRE Workbook. O nome da métrica depende da instrumentação: `http_server_request_duration_seconds_count` é o histograma `http.server.request.duration` do OpenTelemetry convertido para Prometheus; confira o nome real com uma consulta antes de usar.

```yaml
groups:
  - name: orders.slo
    rules:
      - record: orders:request_errors:ratio_rate5m
        expr: |
          sum(rate(http_server_request_duration_seconds_count{service="orders",http_response_status_code=~"5.."}[5m]))
          / sum(rate(http_server_request_duration_seconds_count{service="orders"}[5m]))
      - record: orders:request_errors:ratio_rate1h
        expr: |
          sum(rate(http_server_request_duration_seconds_count{service="orders",http_response_status_code=~"5.."}[1h]))
          / sum(rate(http_server_request_duration_seconds_count{service="orders"}[1h]))
      - alert: OrdersErrorBudgetBurnFast
        expr: orders:request_errors:ratio_rate1h > (14.4 * 0.001) and orders:request_errors:ratio_rate5m > (14.4 * 0.001)
        labels: { severity: critical, service: orders }
        annotations:
          summary: "Consumo rápido do error budget de pedidos"
          runbook_url: "<link do runbook>"
```

Repita o par para 6 h/30 min (6×) e 3 dias/6 h (1×, severidade de ticket). Teste cada alerta com `promtool test rules` usando séries sintéticas acima e abaixo do limiar.

Validação local:

```bash
promtool check rules observability/prometheus/alert-rules.yml
promtool check config observability/prometheus/prometheus.yml
amtool check-config observability/alertmanager/alertmanager.yml
```

Teste unitário de regras com `promtool test rules` (séries sintéticas e alertas esperados).

## Alertmanager

Receivers sem destino real no repositório; URLs de webhook e tokens vêm de segredo do ambiente (`*_file` ou variável), nunca do YAML versionado.

## Grafana

- Provisioning de datasources e dashboards por arquivo; `uid` fixo em cada dashboard e datasource, para links estáveis.
- Dashboards exportados sem `id` numérico e com datasource referenciado por `uid`.
- Para Grafana gerenciado ou remoto: provider Terraform do Grafana ou API, com o mesmo fluxo de manifest e leitura de volta.
- Separe o dashboard de golden signals (entrada) do dashboard de troubleshooting (investigação).

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Sintaxe de regras, templates de anotação | https://prometheus.io/docs/prometheus/latest/configuration/alerting_rules/ e https://prometheus.io/docs/prometheus/latest/configuration/recording_rules/ |
| PromQL | https://prometheus.io/docs/prometheus/latest/querying/basics/ |
| Teste de regras | https://prometheus.io/docs/prometheus/latest/configuration/unit_testing_rules/ |
| Roteamento, inibição, receivers e `*_file` | https://prometheus.io/docs/alerting/latest/configuration/ |
| Provisioning e modelo JSON de dashboard | https://grafana.com/docs/grafana/latest/administration/provisioning/ e https://grafana.com/docs/grafana/latest/dashboards/build-dashboards/view-dashboard-json-model/ |
| Provider Terraform do Grafana | https://registry.terraform.io/providers/grafana/grafana/latest/docs |
