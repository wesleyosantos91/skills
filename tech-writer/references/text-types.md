# Estrutura por tipo de texto

| Tipo | Pergunta do leitor | Estrutura |
| --- | --- | --- |
| Procedimento (how-to) | "Como faço X?" | Objetivo em uma frase; pré-requisitos; passos numerados, um por ação, no imperativo; resultado esperado; solução de problemas |
| Tutorial | "Quero aprender fazendo" | Resultado final mostrado no início; passos que sempre funcionam; nada de alternativas no meio |
| Referência | "Qual o valor exato?" | Tabela consistente (nome, tipo, padrão, descrição); sem narrativa; ordem previsível |
| Conceito (explicação) | "Por que e como funciona?" | Contexto, modelo mental, trade-offs, diagrama quando ajudar |
| Mensagem de erro | "O que deu errado e o que faço?" | O que aconteceu (sem culpar o usuário), por quê, como corrigir; identificador para suporte; sem detalhes internos sensíveis |
| Microcopy (botões, rótulos, dicas) | "O que acontece se eu clicar?" | Verbo de ação específico ("Salvar rascunho"), rótulo igual ao termo usado no resto do produto |
| Nota de versão | "O que muda para mim?" | Agrupado por impacto: incompatibilidades e ações obrigatórias primeiro; depois novidades, correções e depreciações |
| Runbook | "O alarme tocou; o que faço agora?" | Sintoma, impacto, verificação, mitigação passo a passo, escalonamento, rollback; comandos copiáveis |
| Artigo ou post técnico | "Vale meu tempo?" | Título com a promessa; resumo nas primeiras linhas; problema, abordagem, resultado com evidência, limitações |
| README | "O que é e como começo?" | O que é, para quem, início rápido verificado, links para o resto |

## Exemplos e código no texto

- Exemplo mínimo, completo e copiável; saída esperada quando ajudar.
- Valores fictícios claramente marcados (`<seu-token>`); nunca segredos reais.
- Indique versão quando o comportamento depender dela.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Tipos de documentação | https://diataxis.fr/ |
| Procedimentos | https://developers.google.com/style/procedures |
| Mensagens de erro | https://developers.google.com/tech-writing/error-messages |
| Exemplos de código | https://developers.google.com/style/code-samples |
| Notas de versão e changelog | https://keepachangelog.com/pt-BR/1.1.0/ |
| Comunicação global (texto para tradução) | https://learn.microsoft.com/en-us/style-guide/global-communications/ |
