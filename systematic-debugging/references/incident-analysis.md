# Análise de incidentes

O objetivo é aprender e prevenir, não atribuir culpa. Analise evidências fornecidas ou acessíveis com autorização; não acesse produção, não execute mitigação e não altere configuração sem autorização explícita.

## Hotfix (incidente em andamento)

1. **Estabilizar antes de entender:** rollback do último deploy, desligar feature toggle, escalar recursos ou redirecionar tráfego, o que o runbook do alerta prever.
2. Registre cada ação com horário e efeito observado.
3. Correção de código emergencial: escopo mínimo, teste de regressão, revisão por outra pessoa mesmo que rápida, e o harness rodado; o que for pulado fica registrado como dívida explícita.
4. Depois de estabilizar, faça a análise completa abaixo.

## Estrutura da análise

1. **Resumo:** o que aconteceu, impacto e estado (mitigado, resolvido, em andamento).
2. **Linha do tempo:** eventos com horário e fuso, fonte de cada um (log, métrica, deploy, alerta, relato) e o que se sabia em cada momento.
3. **Evidências:** logs, métricas, traces, diffs e deploys com referência verificável; marque lacunas (sinal ausente, retenção expirada).
4. **Hipóteses:** cada uma falsificável, com evidência a favor e contra e o teste que a confirmaria.
5. **Causa raiz:** só a hipótese demonstrada (reprodução, teste, evidência causal).
6. **Fatores contribuintes:** condições que permitiram ou ampliaram o impacto (alerta ausente, timeout ausente, teste inexistente, processo).
7. **Impacto:** usuários, dados, duração, error budget consumido; números só de fonte verificável.
8. **Mitigação e correção:** o que foi feito e o que falta.
9. **Prevenção:** ações com responsável sugerido, prazo e critério de eficácia; lacunas de sinal viram ações de instrumentação ou alerta.

## Regras

- Diferencie fato, hipótese e causa demonstrada em todo o relatório.
- Não invente horários, métricas nem impacto.
- Dados pessoais e segredos não entram no relatório.
- Sem culpa individual: descreva decisões no contexto da informação disponível na hora.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Resposta a incidentes e postmortem sem culpa | Google SRE Book: https://sre.google/sre-book/managing-incidents/ e https://sre.google/sre-book/postmortem-culture/ |
| Bisect para achar o commit causador | https://git-scm.com/docs/git-bisect |
| Diagnóstico da JVM (dumps, JFR) | Guia de troubleshooting da versão do JDK: https://docs.oracle.com/en/java/javase/ |
