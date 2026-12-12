---
name: implementation-planning
description: >-
  Independente de stack. Converte uma especificação ou pedido aprovado em plano
  técnico com tarefas pequenas, ordenadas e verificáveis e uma estratégia de testes
  proporcional ao risco, antes de editar código. Use para mudanças não triviais,
  features novas, correções em vários arquivos ou refatorações. Não use para
  mudanças triviais nem para decidir regras de produto.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Implementation Planning

## Objetivo

Transformar o que foi aprovado em passos pequenos que alguém (pessoa ou agente) execute e verifique um a um. Planejar não autoriza implementar.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Especificação, critérios de aceite ou pedido com escopo definido | Peça; sem critério de aceite, o plano não tem como provar o resultado |
| Código e testes da área afetada | Leia antes de planejar; não planeje sobre suposições |
| ADRs e convenções do projeto (organização de código, regras de dependência, testes) | Siga o padrão dominante no código e registre como inferência |
| Comandos de verificação do projeto | Descubra pelo build e pela CI |

## Fluxo de execução

1. Leia a especificação e os arquivos envolvidos.
2. Mapeie cada critério de aceite para os componentes afetados e para o teste que o comprovará (`references/testing-strategy.md`).
3. Liste só os arquivos e pacotes necessários; nada de pacotes vazios ou abstrações especulativas.
4. Quebre em tarefas pequenas, cada uma com objetivo, arquivos, teste a escrever primeiro (quando couber) e comando de verificação com o resultado esperado.
5. Ordene por dependência: migração e domínio antes do serviço; serviço antes da API.
6. Identifique riscos (transação, concorrência, migração de dados, contrato público, segurança, desempenho) e decisões que exigem aprovação humana.
7. Apresente o plano de forma breve antes de editar.

## Formato

```markdown
## Plano — <identificador ou título>

- [ ] T1 — <objetivo> · arquivos: ... · teste: ... · verificação: <comando> → <esperado>
- [ ] T2 — ...

Estratégia de testes: <tipos por risco, o que fica de fora e por quê>
Riscos: ...
Decisões pendentes: ...
```

Para trabalho que atravessa sessões, grave o plano num arquivo do repositório (por exemplo, junto da especificação) e marque as tarefas concluídas com a evidência.

## Regras de decisão

- Tarefa grande demais para verificar isoladamente deve ser dividida.
- Cada critério de aceite aponta para pelo menos um teste nomeado.
- Declare o que **não** será testado e por quê.
- Decisão técnica sem precedente vira pendência com alternativas, não escolha silenciosa.

## Restrições

- Não edite código durante o planejamento.
- Não prometa ferramentas ou etapas que o projeto não tem configuradas.
- Não reduza limites de qualidade no plano para caber no prazo.

## Contrato de saída

O plano no formato acima, com riscos e decisões pendentes, pronto para aprovação.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/testing-strategy.md` | Definir os testes de cada tarefa conforme o risco |
