# Custo por requisição e densidade

## Fórmulas

```text
custo_por_hora_task   = vCPU × preço_vCPU_hora + GB × preço_GB_hora   (+ armazenamento efêmero extra, se houver)
custo_por_milhão_req  = custo_por_hora_total / (req_por_segundo_sustentado × 3600) × 1 000 000
economia_%            = (custo_baseline − custo_candidato) / custo_baseline × 100
```

- `req_por_segundo_sustentado` vem do teste de carga **dentro do SLO**, não do pico.
- Inclua o número de tasks necessário para a carga real e para o autoscaling (mínimo e máximo), não uma task isolada.
- Para eventos (Kafka, SQS), use eventos por segundo sustentados sem crescimento de lag ou backlog.

## Regras

- Preço vem da página oficial ou da Price List API da AWS, para a **região**, arquitetura (x86 ou ARM) e sistema operacional usados, com a data da consulta. Nunca use preço de memória.
- Descontos (Savings Plans, Spot) entram como cenário separado e declarado.
- Redução de custo que viola SLO não é ganho.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Preços do Fargate por região e arquitetura | https://aws.amazon.com/fargate/pricing/ |
| Price List API (consulta automatizável) | https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonECS/current/region_index.json |
| Graviton | https://aws.amazon.com/ec2/graviton/ |
