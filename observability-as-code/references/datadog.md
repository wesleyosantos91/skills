# Datadog como código

Documentação oficial: API (https://docs.datadoghq.com/api/latest/), provider Terraform (https://registry.terraform.io/providers/DataDog/datadog/latest/docs), servidor MCP (https://docs.datadoghq.com/bits_ai/mcp_server/).

## Estrutura de arquivos

```text
observability/datadog/
├── manifest.json            # IDs e URLs reais, lidos de volta
├── log-pipeline.json        # definição completa dos processadores
├── dashboards/*.json        # formato da API de dashboards
└── monitors/*.json          # name, type, query, message, options, tags, priority
```

## Monitor

```json
{
  "name": "Pedidos | prod | Falha técnica no consumo",
  "type": "query alert",
  "query": "sum(last_5m):count:orders.step.duration{env:prod,service:orders-consumer,outcome:technical_failure} by {env,service,error_code}.as_count() > 0",
  "message": "Limiar PROVISÓRIO. Ação: consultar a Inbox e os logs por error_code. Runbook: <link>",
  "tags": ["service:orders-consumer", "env:prod", "threshold_status:provisional"],
  "priority": 5,
  "draft_status": "draft",
  "options": { "thresholds": { "critical": 0 }, "notify_no_data": false }
}
```

- Agrupe por `env`, `service`, etapa e código de erro normalizado; IDs de negócio ficam nos logs e spans.
- Sem destinatários (`@`) até a publicação manual.
- `notify_no_data` só com decisão explícita: ausência de dados pode ser normal em fluxos raros.

## Formas de aplicação

| Forma | Observações |
| --- | --- |
| Terraform (`datadog_monitor`, `datadog_dashboard_json`, `datadog_logs_custom_pipeline`) | Estado e plano revisáveis; preferido quando o projeto já usa Terraform |
| API REST | Valide monitores com o endpoint de validação antes de criar; atualize por ID |
| Servidor MCP do Datadog | Exige permissão de escrita concedida pelo administrador; envie só os campos suportados; atualizações de dashboard pedem a revisão mais recente; a ferramenta pode forçar monitor como rascunho: não contorne |

## Verificação

- Leia de volta cada recurso e confira título, query e tags.
- Execute as queries dos widgets no período recente; registre as que retornam pontos.
- Gere um evento sintético controlado (não provoque falhas em ambiente compartilhado) e confira a correlação log ↔ trace.
- Percentis desabilitados na conta: não crie widgets p95/p99 que ficarão vazios.

Confirme nomes de recursos e campos na documentação do Datadog e do provider Terraform na data da implementação.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Campos e tipos de monitor, validação | https://docs.datadoghq.com/api/latest/monitors/ |
| Sintaxe de consulta de monitores | https://docs.datadoghq.com/monitors/types/metric/ |
| Dashboards (JSON) | https://docs.datadoghq.com/api/latest/dashboards/ |
| Pipelines de log | https://docs.datadoghq.com/api/latest/logs-pipelines/ |
| SLOs no Datadog | https://docs.datadoghq.com/service_management/service_level_objectives/ |
| Recursos Terraform | https://registry.terraform.io/providers/DataDog/datadog/latest/docs |
