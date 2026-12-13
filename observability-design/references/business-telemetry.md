# Contrato de telemetria de negócio

Padrão para fluxos com Outbox, Inbox, mensageria e OpenTelemetry. Adapte nomes ao domínio. Referência oficial: W3C Trace Context (https://www.w3.org/TR/trace-context/), convenções semânticas do OpenTelemetry (https://opentelemetry.io/docs/specs/semconv/).

## Princípios

1. **Contar transições só depois do commit.** O contador de marco de negócio incrementa depois que o efeito foi persistido (por exemplo, proposta + Outbox gravadas). Replay e duplicata não recontam.
2. **Métrica não é ledger.** Crash entre o commit e o incremento perde uma medição; isso é aceito e documentado. Para contagem exata, use o banco.
3. **Vocabulário controlado.** Dimensões customizadas pequenas e fechadas: tipo de jornada, etapa (`step`), `outcome` e `error_code`. Liste os valores possíveis no contrato.
4. **Uma observação por etapa.** Um timer e um span por etapa; filtros de métrica (por exemplo, `MeterFilter` do Micrometer) só padronizam nomes, sem criar segunda observação.
5. **Identidade de negócio ≠ trace.** `journeyId` (persistido) identifica a jornada; `traceId` identifica uma execução. Replay ou reentrega podem gerar outro trace com os mesmos IDs de negócio.
6. **Contexto através da Outbox.** Persista o contexto W3C (`traceparent`) na Outbox e reabra-o no relay como parent remoto, para ligar a publicação à requisição original.
7. **Backlog separado de tentativas.** Gauges de pendentes e de idade do mais antigo mostram backlog atual; contador de tentativas é cumulativo.

## Tabela do contrato

| Métrica | Tipo | Dimensões | Quando incrementa |
| --- | --- | --- | --- |
| `<domain>.business.transitions` | Counter | `step`, `outcome` | Após commit do efeito novo |
| `<domain>.business.step.duration` | Timer | `step`, `outcome`, `error_code` | Uma amostra por execução, inclusive replay e falha |
| `<domain>.outbox.publish.attempts` | Counter | `outcome` | Por tentativa iniciada do relay |
| `<domain>.outbox.pending` / `oldest.age` | Gauge | — | Leitura periódica; agregar por máximo |
| `<domain>.inbox.duplicates` | Counter | `step` | Ao reconhecer duplicata compatível |

## Logs e spans

| Conceito | Campo no log JSON | Atributo de span |
| --- | --- | --- |
| Identidade de negócio | `business_id` | `<domain>.business.id` |
| Jornada | `journey_id` | `<domain>.journey.id` |
| Evento | `event_id` (igual em todas as tentativas) | `<domain>.event.id` |
| Etapa e resultado | `step`, `outcome`, `error_code` | `<domain>.step`, `<domain>.outcome`, `error.type` |
| Trace | `trace_id`, `span_id` | contexto OTel |
| Deploy | `service`, `env`, `version` | resource attributes |

Atributos de span seguem a regra de nomes do OpenTelemetry: minúsculas, com namespace separado por ponto, sem camelCase, e sem usar namespaces reservados (`otel.*`, os da semconv). `error.type` é atributo da semconv. IDs de negócio vão em logs e spans, **nunca** em tags de métrica. Se um ID não é confiável num ponto de falha, omita em vez de inventar.

## Verificação

- Teste de integração com receptor OTLP de teste que confere os nomes no payload recebido (não só a chamada ao registry).
- Confira unidade efetiva dos timers e temporalidade (delta ou cumulativa) exportadas.
- Cenários de replay e duplicata provando que o contador de transições não reconta.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Regras de nome de atributos e métricas | https://opentelemetry.io/docs/specs/semconv/general/naming/ |
| Propagação de contexto por mensagem | https://opentelemetry.io/docs/specs/semconv/messaging/ |
| Temporalidade (delta × cumulativa) e tipos de instrumento | https://opentelemetry.io/docs/specs/otel/metrics/ |
| Micrometer (`MeterFilter`, observações) | https://docs.micrometer.io/micrometer/reference/ |
