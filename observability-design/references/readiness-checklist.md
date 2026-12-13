# Checklist de prontidão operacional

Classifique cada lacuna como Critical, High, Medium ou Low.

## Sinais

- [ ] RED nos pontos de entrada e USE nos recursos limitados (pools de conexão, filas, threads).
- [ ] Logs estruturados com correlação; sem dados pessoais.
- [ ] Traces nas fronteiras, com propagação em fluxos assíncronos.
- [ ] Health checks distintos para liveness e readiness, sem chamar dependências externas no liveness.

## SLO e alertas

- [ ] SLI e SLO definidos para cada jornada crítica, com meta acordada.
- [ ] Alertas por burn rate em pelo menos duas janelas (rápida e lenta).
- [ ] Cada alerta tem runbook, dono e ação esperada; nenhum alerta "informativo" acordando o plantão.
- [ ] Alertas de backlog e idade para filas e Outbox; alerta para mensagens em DLQ.

## Resiliência

- [ ] Timeouts em todas as chamadas remotas; retry só em operação idempotente, com backoff e jitter.
- [ ] Circuit breaker onde uma dependência lenta pode esgotar recursos.
- [ ] Shutdown gracioso testado.
- [ ] Capacidade conhecida: limite de throughput medido e margem sobre o pico.

## Incidente

- [ ] Runbooks para os alertas, exercitados por alguém que não os escreveu.
- [ ] Rollback documentado e testado; feature toggles para desligar o fluxo novo.
- [ ] Dashboards com a jornada de ponta a ponta.
- [ ] Postmortem sem culpa previsto, com ações rastreadas.

## Custo

- [ ] Retenção de logs definida (nunca ilimitada).
- [ ] Cardinalidade estimada e dentro do orçamento.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| SLO e alertas | `slo-alerting.md` desta Skill e https://sre.google/workbook/ |
| Probes de liveness e readiness | https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/ |
| Postmortem sem culpa | https://sre.google/sre-book/postmortem-culture/ |
