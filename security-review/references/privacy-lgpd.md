# Privacidade e LGPD

Este checklist apoia a revisão técnica; não substitui análise jurídica nem o encarregado (DPO) da organização. Registre como pendência o que depender de decisão jurídica.

## Verificações

| Tema | Pergunta | Evidência esperada |
| --- | --- | --- |
| Inventário | Quais dados pessoais e sensíveis o fluxo coleta, guarda ou transmite? | Lista de campos por entidade, evento e log |
| Finalidade e base legal | Cada dado tem finalidade e base legal identificadas (consentimento, contrato, obrigação legal, legítimo interesse etc.)? | Registro da organização; se ausente, pendência |
| Minimização | O fluxo coleta só o necessário para a finalidade? | Campos justificados |
| Observabilidade | Dados pessoais ausentes de logs, traces, métricas e mensagens de erro? | Configuração de mascaramento; amostras de log |
| Retenção | Prazo de guarda e descarte definidos e implementados (incluindo backups e réplicas)? | Política, job de expurgo, TTL |
| Direitos do titular | Acesso, correção, portabilidade e eliminação são possíveis tecnicamente? | Endpoints ou procedimentos |
| Segurança | Cifragem em trânsito e em repouso, controle de acesso, auditoria de acesso a dados pessoais? | Configuração |
| Transferência internacional | Dados saem do país (região de nuvem, fornecedor)? Há base para a transferência? | Região configurada; contrato; decisão registrada |
| Anonimização | Ambientes de teste e análises usam dados anonimizados ou sintéticos? | Processo de mascaramento |

## Regras

- A LGPD não exige por si só que os dados fiquem no Brasil, mas a transferência internacional tem hipóteses próprias. A região de hospedagem é decisão da organização, registrada em ADR ou política.
- Pseudonimização (hash de CPF, por exemplo) ainda é dado pessoal se for reversível ou relacionável.
- Dado sensível (saúde, biometria, origem racial, religião etc.) exige cuidado reforçado; sinalize sempre.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Texto da lei | LGPD, Lei 13.709/2018: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm |
| Regulamentos e guias da autoridade | ANPD: https://www.gov.br/anpd/ |
| Controles técnicos de privacidade | OWASP ASVS 5.0.0 (capítulos de proteção de dados): https://asvs.owasp.org/ |
