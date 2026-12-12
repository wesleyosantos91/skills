---
name: observability-as-code
description: >-
  Independente de stack; referências para Datadog e para Prometheus, Grafana e
  Alertmanager. Versiona e aplica dashboards, monitores, regras de alerta e
  pipelines de log como arquivos, com manifest de IDs reais, validação antes de
  aplicar, leitura de volta e monitores novos como rascunho. Use ao criar, mudar ou
  aplicar recursos de observabilidade por arquivo, API, Terraform ou MCP. Não use
  para decidir quais sinais medir.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Observability as Code

## Objetivo

Tornar dashboards, alertas e pipelines reprodutíveis e revisáveis: o arquivo no Git é a definição, a aplicação é idempotente, e o estado remoto é conferido, nunca presumido.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Desenho dos sinais, SLOs e alertas | Peça a pergunta operacional de cada painel e alerta; sem ela, não crie o recurso |
| Ferramenta e forma de aplicação (Terraform, API, provisioning de arquivos, MCP) | Descubra no repositório; não introduza uma nova sem decisão registrada |
| Permissão de escrita no backend | Sem permissão comprovada, entregue só os arquivos e marque a aplicação como NOT RUN |
| Manifest de recursos já criados | Crie um; antes, descubra recursos existentes por título e escopo |

## Fluxo de execução

1. **Descoberta:** liste recursos remotos existentes do mesmo escopo (título, tags). Não recrie o que existe; não altere recursos de outra aplicação.
2. **Definição em arquivo:** um arquivo por recurso, no formato da API ou da ferramenta, com tags de escopo (`service`, `env`, `team`).
3. **Validação local:** schema da ferramenta (`promtool check rules`, `terraform validate`, endpoint de validação do backend).
4. **Aplicação:** criar ou atualizar pelo ID do manifest; atualização usa a revisão mais recente lida (evita sobrescrever mudança alheia).
5. **Leitura de volta:** busque o recurso criado e grave ID, URL e data no manifest. Query aceita ou arquivo gerado **não** é recurso criado.
6. **Prova de dados:** execute as queries dos widgets e alertas; registre quais retornam pontos. Sem dados, não preencha com zeros artificiais.
7. **Evidência:** comando ou chamada, resultado e estado (PASS, FAIL, NOT RUN) de cada passo.

## Regras de decisão

- Monitor ou alerta novo nasce como **rascunho** ou sem destinatários, com limiar marcado como provisório, até revisão do baseline e publicação manual.
- Cada alerta tem mensagem com ação esperada, link para runbook e agrupamento por dimensões de baixa cardinalidade (nunca por IDs).
- Atualização de pipeline de logs envia a definição completa dos processadores; não reordene pipelines globais.
- Automação que cria incidentes exige deduplicação durável e atômica; sem isso, mantenha triagem manual.
- Recursos com custo (percentis, índices, retenção, métricas customizadas novas) só com autorização explícita.

## Restrições

- Nunca invente IDs nem URLs no manifest.
- Nunca grave chaves de API ou tokens em arquivo; use variáveis de ambiente ou o cofre do projeto.
- Não altere configuração global da organização (retenção, índices, permissões) a partir desta Skill.
- Não faça importações paralelas que criem cópias do mesmo recurso.

## Contrato de saída

Arquivos de definição, manifest atualizado (`templates/manifest.json`), resultado da validação local, recursos criados ou atualizados com ID e URL lidos de volta, queries com e sem dados, e pendências (publicação manual de monitores, permissões, renderização visual não verificada).

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/datadog.md` | Backend Datadog (API, Terraform ou MCP) |
| `references/prometheus-grafana.md` | Prometheus, Alertmanager e Grafana com provisioning |
| `templates/manifest.json` | Registrar recursos criados |
