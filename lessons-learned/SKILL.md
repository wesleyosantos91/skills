---
name: lessons-learned
description: >-
  Independente de stack. Captura aprendizados não óbvios de uma tarefa e os
  registra no lugar canônico do repositório (instruções do agente, guia
  operacional, ADR proposto ou registro de aprendizados), com evidência e revisão
  humana. Use ao fim de tarefa que revelou algo inesperado, depois de uma correção
  do usuário, quando a mesma falha se repetir ou quando uma regra se mostrou
  ambígua. Não use para registrar histórico (Git) nem estado de tarefa em andamento.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Lessons Learned

## Objetivo

Fazer o repositório aprender: transformar descobertas de uma sessão em conhecimento versionado, válido para qualquer pessoa ou agente, em vez de deixá-las na memória de alguém. A Skill **propõe** e **registra**; não altera requisitos aprovados, ADRs aceitos, metas de qualidade nem instruções globais sem aprovação humana.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Registro de aprendizados do projeto (por exemplo, `docs/ai/lessons-learned.md`) | Proponha criar com o formato de `templates/lesson-entry.md` |
| Instruções globais do agente (`AGENTS.md`, `CLAUDE.md`) e guias operacionais | Sugira o destino; não crie arquivos novos sem autorização |

## Fluxo de execução

1. **Candidatos:** falhas que exigiram diagnóstico, correções do usuário, suposições erradas, comportamento de ferramenta ou ambiente, regras que geraram dúvida.
2. **Evidência:** comando e saída, mensagem do usuário, arquivo e linha, ou documentação oficial com data. Sem evidência, é hipótese.
3. **Filtro:** fica só o que é **não óbvio** (um profissional competente erraria sem saber), **durável**, **novo** (pesquise antes se já está escrito) e **seguro** (sem segredos, dados pessoais ou caminhos privados). Descarte o que é derivável do código ou do Git.
4. **Destino canônico** (uma única fonte por regra):

| Aprendizado | Destino |
| --- | --- |
| Regra que vale para toda tarefa | Instruções globais do agente (proponha; exige aprovação) |
| Falha operacional e sua solução | Seção de diagnóstico do guia operacional pertinente |
| Decisão arquitetural | ADR com status Proposta |
| Sem destino claro ou aguardando aprovação | Só o registro de aprendizados |

5. **Registro:** entrada com ID sequencial (`LL-NNNN`), status (Proposta, Incorporada, Descartada) e link do destino.
6. **Incorporação:** só se estiver no escopo autorizado; senão, fica como Proposta para decisão humana.

## Regras de decisão

- Aprendizado que contradiz requisito ou ADR aceito: registre o conflito como Proposta e peça decisão; não "corrija" o contrato.
- Afirmação de outro agente ou de memória local é hipótese até ser confirmada no repositório ou por execução.

## Contrato de saída

Lista de entradas criadas ou atualizadas (ID, resumo, destino, status) e as que dependem de aprovação.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `templates/lesson-entry.md` | Escrever uma entrada |
| `references/destinations.md` | Escolher o destino e entender como `AGENTS.md`, `CLAUDE.md`, guias e ADRs são carregados |
