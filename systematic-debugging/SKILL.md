---
name: systematic-debugging
description: >-
  Independente de stack. Investiga defeitos, testes falhando, erros de build,
  comportamento inesperado e incidentes pela causa raiz antes de corrigir,
  separando evidência, hipótese e causa demonstrada; tem modos para hotfix
  emergencial e para análise de incidente com postmortem sem culpa. Use quando uma
  verificação der FAIL, um bug for reportado ou houver incidente. Não use para
  implementar funcionalidade nova nem para diagnóstico de runtime da JVM (OOM,
  GC, threads, JFR, heap dump).
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Systematic Debugging

## Princípio

Nenhuma correção sem causa raiz identificada e evidenciada. Tentativas aleatórias escondem o defeito e geram regressões.

## Modos

| Modo | Quando | Diferença |
| --- | --- | --- |
| `investigate` (padrão) | Bug, teste falhando, erro de build | Fluxo completo abaixo |
| `hotfix` | Produção degradada agora | Mitigação primeiro (rollback, feature toggle, escala), com autorização; investigação completa logo depois |
| `incident` | Análise após incidente | `references/incident-analysis.md` e `templates/postmortem.md` |

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Sintoma e como reproduzir | Pergunte; sem reprodução, colete dados antes de corrigir |
| Logs, stack trace, métricas, traces | Peça ou busque com autorização; registre lacunas |
| Harness de verificação do projeto | Descubra pelo build e pela CI |

## Fluxo de execução (modo `investigate`)

1. **Reproduzir:** comando, teste ou requisição determinística; registre a saída real.
2. **Isolar:** leia a mensagem e o stack trace completos; reduza o escopo por camada (entrada HTTP ou mensageria, serviço, domínio, persistência, configuração, ambiente), por mudança recente (`git log`, `git bisect`) e por dado de entrada (ferramentas por sintoma em `references/diagnostic-toolkit.md`).
3. **Hipótese:** uma por vez, falsificável: "falha porque X; se for verdade, Y acontece".
4. **Confirmar:** com a menor intervenção (log temporário, teste focado, consulta); registre hipóteses refutadas.
5. **Corrigir:** primeiro um teste que reproduz o defeito (Red), depois a correção mínima (Green); veja o teste falhar antes da correção e passar depois.
6. **Verificar:** teste focado, depois o harness completo; remova a instrumentação temporária.

## Regras de decisão

- **Três tentativas:** depois de três correções fracassadas para o mesmo problema, pare; o problema é provavelmente de desenho ou de entendimento do contrato. Apresente as evidências e proponha revisão.
- Falha de ambiente (Docker indisponível, porta ocupada, versão errada do runtime) é impedimento: registre a verificação como NOT RUN, sem omitir.
- Correlação não é causalidade: sem demonstração, declare "causa provável" com o grau de confiança.
- Defeito trivial e óbvio (erro de digitação com teste que já o pega) dispensa hipóteses formais, não a verificação.

## Restrições

- Não desabilite testes, não capture e ignore exceções nem altere o contrato para "resolver" a falha.
- Não declare a correção sem rodar de novo a reprodução original.
- Não apague o histórico do FAIL; ele fica registrado junto da correção.
- Não acesse produção nem execute mitigação sem autorização explícita.

## Contrato de saída

Sintoma, reprodução, causa raiz (ou causa provável com confiança), evidência, hipóteses descartadas, correção, teste de regressão e verificações executadas com estado.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/incident-analysis.md` | Modos `incident` e `hotfix` |
| `references/diagnostic-toolkit.md` | Escolher a ferramenta de isolamento pelo sintoma (bisect, teste intermitente, thread dump, lock no banco) |
| `templates/postmortem.md` | Registrar o postmortem |
