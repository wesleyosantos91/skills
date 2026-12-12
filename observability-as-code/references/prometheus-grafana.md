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
