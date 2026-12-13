---
name: observability-design
description: >-
  Independente de stack e de fornecedor. Projeta e revisa a observabilidade de um fluxo de negócio ou técnico: métricas
  (RED, USE, sinais de ouro), logs estruturados, traces e correlação, telemetria de
  negócio, SLIs, SLOs, alertas, runbooks, prontidão para incidentes e custo de
  telemetria, preservando a solução já usada no projeto. Use ao criar ou alterar
  fluxo crítico, definir SLO ou alerta, preparar um serviço para produção ou quando
  faltou sinal num incidente. Não use para medir desempenho.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Observability Design

## Objetivo

Garantir que um fluxo possa ser operado: saber se está saudável, por que degradou e quem foi afetado. Neutra quanto a fornecedor: **preserve o backend e a instrumentação que o projeto já usa**. Ferramenta nova (Datadog, Prometheus, agente, biblioteca) é decisão arquitetural, registrada em ADR.

## Modos

| Modo | Pedido típico | Saída |
| --- | --- | --- |
| `design` (padrão) | Instrumentar fluxo novo ou alterado | Tabela de sinais, SLIs, alertas, testes |
| `slo` | Definir ou revisar SLI, SLO, error budget | `templates/slo.md` |
| `readiness` | "Está pronto para produção?", revisão SRE | Checklist de prontidão com lacunas e severidade |
| `runbook` | Alerta sem procedimento | `templates/runbook.md` |

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Instrumentação e backend existentes (OpenTelemetry, formato de log; em Java/Spring: Actuator e Micrometer) | Descubra pelo build e pela configuração |
| Descrição do fluxo e de quem é afetado | Pergunte |
| Metas de negócio (disponibilidade, latência) | SLO fica **a definir com o negócio**; nunca invente a meta |

## Fluxo de execução (modo `design`)

1. **Pergunta operacional:** o que alguém de plantão precisa responder sobre este fluxo.
2. **Sinais:** serviços → RED (taxa, erros, duração); recursos (pools, filas, threads) → USE (utilização, saturação, erros); sintetize nos sinais de ouro.
3. **Métricas:** nome, tipo (contador, timer, gauge, distribution), unidade e tags. Estime o número de séries. Com OpenTelemetry, use os nomes das convenções semânticas (`http.server.request.duration` etc.) antes de criar nomes próprios.
4. **Telemetria de negócio**, quando o fluxo tem marcos de negócio: siga `references/business-telemetry.md`.
5. **Logs:** estruturados, com correlação (trace id, span id, IDs de negócio), nível adequado, sem dados pessoais nem segredos.
6. **Traces:** spans nas fronteiras (HTTP, mensageria, banco, chamadas externas); propagação de contexto em execução assíncrona (em Java, inclusive Virtual Threads); amostragem.
7. **SLI e SLO:** SLI calculável a partir de um sinal existente; SLO com janela e meta acordadas; error budget (fórmulas em `references/slo-alerting.md`).
8. **Alertas:** sobre sintomas do SLO, por burn rate em duas janelas (14,4× em 1 h e 5 min; 6× em 6 h e 30 min; 1× em 3 dias e 6 h para ticket), não sobre causas isoladas; cada alerta com ação esperada e runbook.
9. **Custo:** volume de séries, logs e spans; retenção; o que amostrar.
10. **Verificação:** teste que prova a emissão de métricas e a correlação (receptor OTLP de teste; em Java/Micrometer, `SimpleMeterRegistry`), com comando e resultado registrados.

## Regras de decisão

- Nunca use como tag de métrica: IDs (de negócio, trace, evento), e-mail, chave de idempotência, mensagem de exceção, valores livres.
- Evento de negócio vira log **ou** métrica conforme a pergunta; os dois só com motivo.
- Gauge de backlog lido de várias réplicas do mesmo banco agrega por **máximo**, não por soma.
- Percentis de alto custo (por exemplo, distribuições com percentis no backend) só com revisão de custo.
- Plataforma AWS nativa: carregue `references/aws-cloudwatch.md`.

## Restrições

- Não exponha endpoints de métricas publicamente só para exportar.
- Não altere contratos de domínio (eventos, DTOs) apenas para carregar telemetria; prefira projeções locais.

## Contrato de saída

| Sinal | Tipo | Tags | Séries estimadas | Origem | Pergunta que responde |
| --- | --- | --- | --- | --- | --- |

Mais: SLIs e SLOs propostos (aprovação pendente), alertas com ação e runbook, impacto de custo e os testes que comprovam a instrumentação.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/business-telemetry.md` | Fluxo com marcos de negócio (exemplos em Java/Micrometer), Outbox, mensageria ou jornadas entre serviços |
| `references/slo-alerting.md` | Modo `slo`, alertas por burn rate, escolha de SLI, nomes de telemetria do OpenTelemetry |
| `references/readiness-checklist.md` | Modo `readiness` |
| `references/aws-cloudwatch.md` | Workloads na AWS com CloudWatch ou X-Ray |
| `templates/slo.md` | Modo `slo` |
| `templates/runbook.md` | Modo `runbook`, ou alerta novo |

## Exemplo

> Fluxo: confirmação de pagamento. RED via `http.server.requests` (já existente) filtrado por rota; contador novo `payment.confirmations` com tags `outcome` e `method` (cerca de 12 séries). Log estruturado no erro do gateway com trace id e ID do pagamento. SLI: proporção de confirmações sem erro em 5 minutos; SLO a definir com o negócio. Alerta por burn rate, com runbook.
