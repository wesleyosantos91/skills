# AWS: CloudWatch e X-Ray

## Logs

- Defina `retention_in_days` em todo log group; retenção ilimitada acumula custo.
- Logs em JSON estruturado, com `request_id` e trace id.

CloudWatch Logs Insights usa `pct(campo, percentil)` para percentis:

```sql
filter @type = "REPORT"
| stats pct(@duration, 50) as p50, pct(@duration, 95) as p95, pct(@duration, 99) as p99 by bin(5m)
```

```sql
filter @message like /ERROR/
| stats count() as erros by bin(5m)
```

## Métricas e alarmes por serviço

| Serviço | Métrica | Estatística | Alarme quando |
| --- | --- | --- | --- |
| Lambda | `Errors` | Sum | > 0 ou acima da taxa tolerada |
| Lambda | `Throttles` | Sum | > 0 |
| Lambda | `Duration` | p99 | > 80% do timeout |
| Lambda | `ConcurrentExecutions` | Maximum | > 80% da concorrência reservada |
| API Gateway | `5XXError` | Average (taxa) | > limite do SLO |
| API Gateway | `Latency` | p99 | > SLO |
| SQS | `ApproximateAgeOfOldestMessage` | Maximum | > lag tolerado |
| SQS (DLQ) | `ApproximateNumberOfMessagesVisible` | Maximum | > 0 |
| DynamoDB | `ThrottledRequests` | Sum | > 0 |

Na DLQ, alarme em `ApproximateNumberOfMessagesVisible`: mensagens movidas pela redrive policy não incrementam `NumberOfMessagesSent` da DLQ.

Cada alarme com `alarm_description` apontando o runbook, `ok_actions` e `treat_missing_data` definido conscientemente.

## Tracing

Use OpenTelemetry (AWS Distro for OpenTelemetry ou o SDK do OpenTelemetry): os SDKs e o daemon do X-Ray entraram em modo de manutenção em 25/02/2026, com fim de suporte em 25/02/2027 (https://docs.aws.amazon.com/xray/latest/devguide/xray-sdk-migration.html). O OpenTelemetry mantém a instrumentação portável e exporta para X-Ray ou outro backend. Em Lambda, use a layer do ADOT ou o tracing ativo da função.

Confirme nomes de métricas, estatísticas e limites na documentação da AWS da data da consulta.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Métricas de cada serviço (nome, dimensão, estatística) | Seção "Monitoring" do guia do serviço, por exemplo https://docs.aws.amazon.com/lambda/latest/dg/monitoring-metrics.html |
| Sintaxe do Logs Insights | https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CWL_QuerySyntax.html |
| Alarmes (`treat_missing_data`, métricas compostas) | https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/AlarmThatSendsEmail.html |
| SLOs nativos (Application Signals) | https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-ServiceLevelObjectives.html |
| Migração do X-Ray SDK para OpenTelemetry | https://docs.aws.amazon.com/xray/latest/devguide/xray-sdk-migration.html |
