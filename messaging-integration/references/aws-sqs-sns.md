# AWS: SQS, SNS e EventBridge

## SQS com Lambda

- Ative `ReportBatchItemFailures` e devolva só os IDs das mensagens que falharam; sem isso, uma falha reprocessa o lote inteiro.
- Visibility timeout da fila: pelo menos **6 vezes** o timeout da função, conforme a recomendação da AWS para event source mapping.
- Redrive policy com DLQ e `maxReceiveCount` definido; considere o throttling da Lambda ao escolher o valor e confira a recomendação atual da AWS.
- Retenção da DLQ maior que a da fila de origem, para dar tempo de investigar (máximo de 14 dias).

```java
public SQSBatchResponse handleRequest(SQSEvent event, Context context) {
    var failures = new ArrayList<SQSBatchResponse.BatchItemFailure>();
    for (var message : event.getRecords()) {
        try {
            handler.handle(parse(message.getBody())); // idempotente
        } catch (Exception e) {
            failures.add(new SQSBatchResponse.BatchItemFailure(message.getMessageId()));
        }
    }
    return new SQSBatchResponse(failures);
}
```

## Fan-out com SNS e filter policy (Terraform)

Um tópico, uma fila por interesse e filter policy por atributo (https://docs.aws.amazon.com/sns/latest/dg/sns-message-filtering.html).

```hcl
resource "aws_sns_topic_subscription" "pessoa_fisica" {
  topic_arn     = aws_sns_topic.pessoa.arn
  protocol      = "sqs"
  endpoint      = aws_sqs_queue.pessoa_fisica.arn
  filter_policy = jsonencode({ tipo_pessoa = ["pessoa_fisica"] })
}

resource "aws_sqs_queue_policy" "pessoa_fisica" {
  queue_url = aws_sqs_queue.pessoa_fisica.url
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect    = "Allow"
      Principal = { Service = "sns.amazonaws.com" }
      Action    = "sqs:SendMessage"
      Resource  = aws_sqs_queue.pessoa_fisica.arn
      Condition = { ArnEquals = { "aws:SourceArn" = aws_sns_topic.pessoa.arn } }
    }]
  })
}
```

- Prefira `Principal = { Service = "sns.amazonaws.com" }` a `Principal = "*"`, mantendo a condição `aws:SourceArn`.
- Cada fila assinante com sua própria DLQ e alarme.
- Filter policy por atributo de mensagem (padrão) ou pelo corpo (`filter_policy_scope = "MessageBody"`).

## EventBridge

- `source` e `detail-type` estáveis e versionados; `detail` com `eventId`.
- Toda regra com DLQ no target e retry policy configurada.
- Archive e replay para reprocessamento.

## Retry no produtor

Para chamadas de publicação, use retry com backoff exponencial e jitter (o SDK da AWS já faz retry padrão; não empilhe outro sem limite).

Confirme limites e recomendações na documentação da AWS na data da implementação.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Lambda com SQS (batch item failures, visibility timeout, escala) | https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html |
| DLQ e redrive | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html |
| Filtros de assinatura do SNS | https://docs.aws.amazon.com/sns/latest/dg/sns-message-filtering.html |
| Retry do SDK | https://docs.aws.amazon.com/sdkref/latest/guide/feature-retry-behavior.html |
| Recursos Terraform | https://registry.terraform.io/providers/hashicorp/aws/latest/docs |
