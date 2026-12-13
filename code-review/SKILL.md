---
name: code-review
description: >-
  Independente de stack. Revisa código em qualquer linguagem (diff, commit,
  branch, Pull Request, trecho colado, arquivo ou diretório, incluindo testes,
  Dockerfile, compose, Terraform e pipelines de CI/CD) quanto a correção, bugs,
  aderência ao contrato, concorrência, arquitetura, testes, segurança e
  manutenibilidade, com achados priorizados e verificáveis. Use sempre que
  pedirem revisão, review, segunda opinião ou avaliação de qualidade de código,
  inclusive em perguntas informais como "o que acha desse código?", "tem bug
  aqui?", "o que está errado?", "isso está bom?", "quebra o contrato?" ou "está
  pronto para merge ou produção?". Não use para corrigir sem autorização,
  escrever código ou testes novos, nem como checklist de abertura de PR.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Code Review

## Objetivo

Encontrar defeitos reais antes da integração, com evidência e correção proposta. A revisão do agente não substitui a revisão humana exigida pelo projeto. Somente leitura: não edita arquivos.

## Modos

| Modo | Alvo | Diferença |
| --- | --- | --- |
| `diff` (padrão) | Diff local, branch ou Pull Request | Foca no que mudou e no contexto ao redor |
| `analysis` | Arquivo ou diretório, sem diff | Prioriza pontos de entrada e arquivos mais alterados (`git log --stat`); limite de 15 achados |
| `pipeline` | Workflows de CI/CD | Aplica `references/cicd-checklist.md` |

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Alvo da revisão | Diff da working tree; se vazio, pergunte |
| Branch base | Descubra a padrão (`git symbolic-ref refs/remotes/origin/HEAD`); não presuma `main` |
| Requisito ou especificação da mudança | Revise contra a intenção declarada no commit ou PR e diga que não havia contrato |
| Regras do projeto (`AGENTS.md`, ADRs, convenções) | Use apenas o checklist desta Skill |

## Fluxo de execução

1. Obtenha o diff completo (`git diff`, `git diff --cached`, `git diff <base>...HEAD`) e a lista de arquivos, inclusive novos não rastreados.
2. Confira se o escopo bate com a intenção; arquivo inesperado é achado.
3. Leia o requisito e o código ao redor das linhas alteradas, não só o trecho modificado.
4. Aplique o checklist e aprofunde quando o diff tocar a área:
   - fronteiras entre módulos: dependência proibida, ciclo, camada de domínio importando infraestrutura;
   - SQL e migrações: lock longo em tabela grande, migração não reversível, índice ausente, mudança incompatível com a versão anterior da aplicação em execução;
   - entrada externa, autenticação, segredos, dependências novas: validação, autorização por recurso, segredo no código, licença e vulnerabilidades conhecidas;
   - caminho quente: N+1, consulta sem paginação, I/O em laço, pool ou timeout ausente.
5. Confirme cada achado lendo o código ou executando um teste. Diferencie **confirmado** de **suspeita**.
6. Classifique pela `references/severity-matrix.md` e emita o veredito.

## Checklist

**Correção e contrato**
- Comportamento corresponde ao requisito, incluindo códigos de erro e formato de resposta.
- Erros, limites, nulos, concorrência e transações tratados.
- Nada fora do escopo; nenhuma mudança não pedida em CI, configuração de agentes ou limites de qualidade.

**Testes** (detalhe em `references/test-review.md`)
- Cada comportamento novo tem teste que falharia sem a mudança; correção de bug tem teste de regressão.
- Asserções verificam o resultado, não só a ausência de exceção.
- Nenhum teste removido, desabilitado ou enfraquecido.

**Segurança básica**
- Sem segredo no código ou no diff; entradas validadas nas bordas; sem injeção (SQL, comando, XSS); sem dado sensível em log.

**Manutenibilidade**
- Nomes expressivos; sem duplicação real nem abstração especulativa; complexidade proporcional (funções muito longas, aninhamento profundo).
- Dependências novas justificadas.

## Regras de decisão

- Preferência de estilo não é defeito; formatação é papel de ferramenta.
- Segredo encontrado: reporte só `arquivo:linha` com o valor mascarado.
- Sem achados: diga explicitamente que não encontrou problemas e o que foi coberto.

## Contrato de saída

```markdown
## Code Review — <alvo>

Escopo revisado: <arquivos, base, o que não foi revisado>

| # | Severidade | Arquivo:linha | Achado (cenário concreto de falha) | Correção proposta | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Critical/High/Medium/Low | | | | confirmado/suspeita |

Pontos positivos: <opcional, breve>
**Veredito: APPROVE | REQUEST CHANGES | COMMENT** — <motivo>
```

Ordene do mais grave ao menos grave.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/severity-matrix.md` | Sempre, ao classificar achados e decidir o veredito |
| `references/test-review.md` | O diff altera ou deveria alterar testes, ou o pedido é revisão de QA |
| `references/cicd-checklist.md` | Modo `pipeline` |
