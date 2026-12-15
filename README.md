<h1 align="center">Agent Skills para engenharia de software</h1>

<p align="center">
  Planeje entregas, revise código e investigue falhas com o agente que você já usa.
</p>

<p align="center">
  <a href="#catálogo"><img src="https://img.shields.io/badge/Agent_Skills-53-0969da?style=flat&amp;logo=github&amp;logoColor=white" alt="53 Agent Skills"></a>
  <a href="#exemplo-de-uso"><img src="https://img.shields.io/badge/idioma-pt--BR-15803d?style=flat" alt="Idioma do catálogo em português do Brasil"></a>
  <a href="docs/validacao.md"><img src="https://img.shields.io/badge/Python-3.9%2B-326994?style=flat&amp;logo=python&amp;logoColor=ffd43b" alt="Python 3.9 ou superior para validação"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/wesleyosantos91/skills?style=flat&amp;label=licen%C3%A7a&amp;color=6d4bc3" alt="Licença MIT"></a>
  <a href="https://github.com/wesleyosantos91/skills/commits/main/"><img src="https://img.shields.io/github/last-commit/wesleyosantos91/skills?style=flat&amp;color=0969da" alt="Último commit na branch main"></a>
  <br>
  <a href="https://code.claude.com/docs/en/skills"><img src="https://img.shields.io/badge/Claude_Code-292524?style=flat&amp;logo=claude&amp;logoColor=F59B72" alt="Claude Code"></a>
  <a href="https://developers.openai.com/codex/skills/"><img src="https://img.shields.io/badge/OpenAI_Codex-0f766e?style=flat" alt="OpenAI Codex"></a>
  <a href="https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills"><img src="https://img.shields.io/badge/GitHub_Copilot-24292f?style=flat&amp;logo=githubcopilot&amp;logoColor=white" alt="GitHub Copilot"></a>
  <a href="https://docs.devin.ai/cli/extensibility/skills/overview"><img src="https://img.shields.io/badge/Devin_CLI-175CD3?style=flat" alt="Devin CLI"></a>
</p>

<p align="center">
  <a href="#instalação"><strong>Instalação</strong></a> ·
  <a href="#exemplo-de-uso"><strong>Exemplo de uso</strong></a> ·
  <a href="#catálogo"><strong>Catálogo</strong></a> ·
  <a href="docs/validacao.md"><strong>Validação</strong></a> ·
  <a href="CONTRIBUTING.md"><strong>Como contribuir</strong></a> ·
  <a href="LICENSE"><strong>Licença</strong></a>
</p>

O catálogo reúne **53 skills em português** no padrão [Agent Skills](https://agentskills.io/specification). Cada pasta traz o procedimento, as referências e o formato de saída de uma tarefa. Instale só as skills que fazem sentido para o seu projeto.

Você também pode usar os **29 modelos** e **4 scripts** sem um agente. Explore o [modelo de decisão arquitetural](architecture-decision/templates/adr.md), o [runbook de operação](observability-design/templates/runbook.md) e o [verificador de compatibilidade Avro](kafka-avro-schema-evolution/scripts/check_avro_compat.py).

## Instalação

Experimente a [`project-discovery`](project-discovery/SKILL.md) para conhecer um repositório antes de fazer a primeira alteração. Com o Git instalado, clone o catálogo fora do projeto que você quer mapear.

```sh
git clone https://github.com/wesleyosantos91/skills.git
cd skills
```

Copie a pasta inteira da skill, incluindo referências, modelos e scripts, para um dos diretórios abaixo. Para compartilhar com a equipe, use o caminho relativo à raiz do projeto e versione a pasta copiada.

| Agente | Só para você | No projeto | Como chamar no chat |
| --- | --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `.claude/skills/` | `/project-discovery` |
| [Codex CLI e extensão da IDE](https://developers.openai.com/codex/skills/) | `~/.agents/skills/` | `.agents/skills/` | `$project-discovery` |
| GitHub Copilot no [CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills) ou [VS Code](https://code.visualstudio.com/docs/agent-customization/agent-skills) | `~/.copilot/skills/` | `.github/skills/` | `/project-discovery` |
| [Devin CLI](https://docs.devin.ai/cli/extensibility/skills/overview) | `~/.agents/skills/` | `.devin/skills/` | `/project-discovery` |

**Usa mais de um agente?** Codex, GitHub Copilot CLI e Devin CLI também reconhecem uma única cópia em `.agents/skills/` no projeto ou `~/.agents/skills/` no seu perfil.

Execute um dos exemplos abaixo na raiz do catálogo. A primeira linha define o destino pessoal do Claude Code. Para Codex e Devin CLI, troque `.claude` por `.agents`. Para GitHub Copilot, use `.copilot`.

<details>
<summary><strong>Bash</strong> · Linux, macOS ou Git Bash</summary>

```bash
destino="$HOME/.claude/skills"
mkdir -p "$destino"
if [ ! -e "$destino/project-discovery" ]; then
  cp -R project-discovery "$destino/"
fi
ls "$destino/project-discovery/SKILL.md"
```

</details>

<details>
<summary><strong>PowerShell</strong> · Windows</summary>

```powershell
$destino = Join-Path $HOME '.claude/skills'
New-Item -ItemType Directory -Force -Path $destino | Out-Null
if (-not (Test-Path -LiteralPath "$destino/project-discovery")) {
    Copy-Item -Recurse -LiteralPath ./project-discovery -Destination $destino
}
Get-Item -LiteralPath "$destino/project-discovery/SKILL.md"
```

</details>

O último comando deve mostrar o arquivo `project-discovery/SKILL.md`. Os exemplos preservam uma instalação existente. Para atualizar, rode `git pull --ff-only` no catálogo e compare a pasta nova com a instalada antes de substituí-la.

### Primeiro pedido

Abra uma sessão no projeto que deseja conhecer. No Claude Code, no GitHub Copilot ou no Devin CLI, envie o pedido abaixo. No Codex, substitua `/project-discovery` por `$project-discovery`.

```text
/project-discovery Mapeie os módulos, os pontos de entrada e os comandos
de teste deste projeto. Cite os arquivos que sustentam cada conclusão.
Mostre o resultado no chat, sem alterar arquivos nem executar o build.
```

O resultado esperado é um [mapa do projeto](project-discovery/templates/project-map.md) que separa fatos, inferências e perguntas em aberto. Se o agente não encontrar a skill, confira se `SKILL.md` está diretamente em `skills/project-discovery/` e abra uma nova sessão. No GitHub Copilot CLI, você também pode usar `/skills reload` e depois `/skills get project-discovery` para confirmar o caminho.

## Exemplo de uso

**O cliente repetiu uma compra após um timeout e recebeu dois números de pedido.** Para investigar o problema e testar a correção, copie as pastas completas das skills que pretende usar e adapte os pedidos abaixo ao seu projeto.

| Etapa | Skill | Pedido ao agente |
| --- | --- | --- |
| Investigar | [`systematic-debugging`](systematic-debugging/SKILL.md) | Reconstrua a sequência das duas requisições a partir dos logs e testes. Que evidência falta para confirmar a causa? |
| Definir o comportamento | [`http-idempotency`](http-idempotency/SKILL.md) | Proponha o contrato de `POST /pedidos` quando duas requisições usam a mesma `Idempotency-Key` em paralelo ou com conteúdos diferentes. |
| Testar a correção | [`tdd-workflow`](tdd-workflow/SKILL.md) | Escreva um teste que envie duas requisições simultâneas com a mesma chave e verifique que só um pedido foi gravado. |
| Revisar | [`code-review`](code-review/SKILL.md) | Confira no diff se a proteção funciona com duas réplicas do serviço e se o teste falharia antes da correção. |

## Catálogo

Abra uma área para ver as skills e o que pedir a cada uma. Os links levam ao `SKILL.md` com o procedimento completo. A instalação de uma skill não autoriza o agente a fazer commits, enviar alterações ou executar operações em produção.

<details>
<summary><strong>Produto, planejamento e entrega</strong> · 9 skills</summary>

| Skill | Tarefa |
| --- | --- |
| [`project-discovery`](project-discovery/SKILL.md) | Mapear módulos, dependências e comandos de um projeto desconhecido. |
| [`product-requirements`](product-requirements/SKILL.md) | Delimitar o MVP e escrever um documento de requisitos de produto (PRD). |
| [`spec-driven-development`](spec-driven-development/SKILL.md) | Converter requisitos em regras verificáveis e cenários de aceitação. |
| [`change-impact-analysis`](change-impact-analysis/SKILL.md) | Identificar consumidores, dados e fluxos afetados por uma mudança. |
| [`implementation-planning`](implementation-planning/SKILL.md) | Ordenar tarefas, dependências e testes de uma implementação. |
| [`plan-execution`](plan-execution/SKILL.md) | Executar um plano aprovado e registrar onde retomar o trabalho. |
| [`feature-delivery`](feature-delivery/SKILL.md) | Conduzir uma funcionalidade dos critérios de aceite à revisão final. |
| [`tech-debt-assessment`](tech-debt-assessment/SKILL.md) | Priorizar dívida técnica por impacto, custo e evidências no código. |
| [`lessons-learned`](lessons-learned/SKILL.md) | Registrar uma descoberta recorrente no guia ou na decisão correspondente. |

</details>

<details>
<summary><strong>Qualidade, testes e Git</strong> · 10 skills</summary>

| Skill | Tarefa |
| --- | --- |
| [`tdd-workflow`](tdd-workflow/SKILL.md) | Reproduzir uma falha em teste, corrigir e refatorar. |
| [`systematic-debugging`](systematic-debugging/SKILL.md) | Isolar a causa de uma falha e testar hipóteses com evidências. |
| [`code-review`](code-review/SKILL.md) | Revisar um diff, um módulo ou um pipeline e classificar os achados. |
| [`code-simplification`](code-simplification/SKILL.md) | Remover duplicações e abstrações sem mudar o comportamento. |
| [`security-review`](security-review/SKILL.md) | Revisar controles de acesso, exposição de dados e tratamento de entradas. |
| [`dependency-upgrade`](dependency-upgrade/SKILL.md) | Planejar a atualização de dependências e verificar compatibilidade. |
| [`performance-optimization`](performance-optimization/SKILL.md) | Comparar latência, vazão e consumo de recursos antes e depois da mudança. |
| [`verification-before-completion`](verification-before-completion/SKILL.md) | Conferir os critérios de aceite e registrar testes, resultados e lacunas. |
| [`semantic-commit`](semantic-commit/SKILL.md) | Escrever ou validar mensagens em português no padrão Conventional Commits. |
| [`git-delivery`](git-delivery/SKILL.md) | Organizar commits e preparar um pull request com evidências. |

</details>

<details>
<summary><strong>Arquitetura e APIs</strong> · 8 skills</summary>

| Skill | Tarefa |
| --- | --- |
| [`system-designer`](system-designer/SKILL.md) | Desenhar ou revisar um sistema de ponta a ponta, estimar capacidade e definir como validar escala e recuperação. |
| [`microservices-patterns`](microservices-patterns/SKILL.md) | Escolher padrões para separar serviços, integrar dados e tratar falhas entre transações independentes. |
| [`architecture-decision`](architecture-decision/SKILL.md) | Comparar alternativas, documentar a decisão em ADR e desenhar visões C4. |
| [`architecture-guard`](architecture-guard/SKILL.md) | Verificar limites entre módulos e a direção das dependências. |
| [`rest-api-contract`](rest-api-contract/SKILL.md) | Definir rotas, respostas de erro e regras de compatibilidade de uma API REST. |
| [`http-idempotency`](http-idempotency/SKILL.md) | Tratar repetições e requisições simultâneas em operações de escrita. |
| [`contract-testing`](contract-testing/SKILL.md) | Testar se produtores e consumidores respeitam o contrato de uma API ou evento. |
| [`resilience-patterns`](resilience-patterns/SKILL.md) | Escolher limites de tempo, políticas de repetição e circuit breakers. |

**Exemplos para um sistema de reservas**

- [`system-designer`](system-designer/templates/design-brief.md) — “Desenhe o fluxo de reserva da última vaga. Compare confirmação imediata e processamento em fila. Que dados faltam para dimensionar o pico?”
- [`microservices-patterns`](microservices-patterns/templates/interaction-review.md) — “A reserva foi gravada, mas a notificação se perdeu. Compare Outbox e Saga para esse caso e mostre como testar a recuperação sem duplicar o envio.”

Para casos fora dos guias, as duas skills orientam o agente a consultar os [diagramas e exemplos da AWS](https://aws.amazon.com/architecture/) e o [catálogo de padrões da Microsoft](https://learn.microsoft.com/en-us/azure/architecture/patterns/). Para padrões de microsserviços, também adotam o [microservices.io de Chris Richardson](https://microservices.io/patterns/) como referência técnica confiável. Garantias de cada tecnologia exigem confirmação na documentação oficial ou na especificação aplicável.

</details>

<details>
<summary><strong>Dados e mensageria</strong> · 4 skills</summary>

| Skill | Tarefa |
| --- | --- |
| [`database-migration`](database-migration/SKILL.md) | Planejar mudanças de esquema e migrações de dados em bancos relacionais. |
| [`messaging-integration`](messaging-integration/SKILL.md) | Projetar produtores e consumidores com Kafka, SQS, SNS ou EventBridge. |
| [`transactional-outbox-inbox`](transactional-outbox-inbox/SKILL.md) | Coordenar transações de banco, publicação de eventos e deduplicação. |
| [`kafka-avro-schema-evolution`](kafka-avro-schema-evolution/SKILL.md) | Verificar a compatibilidade de alterações em arquivos `.avsc` com o Schema Registry. |

</details>

<details>
<summary><strong>Infraestrutura e observabilidade</strong> · 5 skills</summary>

| Skill | Tarefa |
| --- | --- |
| [`local-environment`](local-environment/SKILL.md) | Montar um ambiente local com Docker Compose e serviços de apoio. |
| [`container-image`](container-image/SKILL.md) | Revisar Dockerfiles, camadas, tamanho e permissões da imagem. |
| [`terraform-module`](terraform-module/SKILL.md) | Criar ou revisar módulos de infraestrutura com Terraform ou OpenTofu. |
| [`observability-design`](observability-design/SKILL.md) | Definir métricas, logs, rastreamento, objetivos de serviço e alertas. |
| [`observability-as-code`](observability-as-code/SKILL.md) | Versionar painéis e alertas no Datadog ou com Prometheus e Grafana. |

</details>

<details>
<summary><strong>Java, JVM e desempenho</strong> · 9 skills</summary>

| Skill | Tarefa |
| --- | --- |
| [`java-package-conventions`](java-package-conventions/SKILL.md) | Organizar e converter pacotes Java por funcionalidade, camadas, Hexagonal, Clean Architecture, Onion, Vertical Slice, contexto DDD ou componente. |
| [`java-stack-patterns`](java-stack-patterns/SKILL.md) | Aplicar padrões de Spring Boot, Quarkus, Micronaut e Jakarta EE. |
| [`java-api-first`](java-api-first/SKILL.md) | Gerar interfaces e modelos Java a partir de um contrato OpenAPI. |
| [`java-quality-gates`](java-quality-gates/SKILL.md) | Configurar e interpretar verificações de estilo, cobertura e testes de mutação. |
| [`java-concurrency`](java-concurrency/SKILL.md) | Revisar estado compartilhado, sincronização e uso de virtual threads. |
| [`java-jvm-internals`](java-jvm-internals/SKILL.md) | Entender bytecode, carregamento de classes e compilação JIT no HotSpot. |
| [`java-jvm-diagnostics`](java-jvm-diagnostics/SKILL.md) | Investigar CPU alta, falta de memória, travamentos e picos de latência. |
| [`java-performance-testing`](java-performance-testing/SKILL.md) | Desenhar benchmarks com JMH e comparar medições reproduzíveis. |
| [`java-jvm-optimization`](java-jvm-optimization/SKILL.md) | Ajustar heap, coletor de lixo e limites do contêiner com base em medições. |

</details>

<details>
<summary><strong>Migrações Java</strong> · 5 skills</summary>

| Skill | Tarefa |
| --- | --- |
| [`java-jdk-migration`](java-jdk-migration/SKILL.md) | Identificar incompatibilidades ao migrar entre JDKs LTS do 8 ao 25. |
| [`java-spring-boot-migration`](java-spring-boot-migration/SKILL.md) | Planejar a atualização entre versões principais do Spring Boot. |
| [`java-jakarta-migration`](java-jakarta-migration/SKILL.md) | Migrar de `javax.*` para `jakarta.*` ou atualizar a versão do Jakarta EE. |
| [`java-quarkus-migration`](java-quarkus-migration/SKILL.md) | Revisar requisitos de build e extensões ao atualizar o Quarkus. |
| [`java-framework-migration`](java-framework-migration/SKILL.md) | Avaliar o custo e a viabilidade de trocar de framework Java. |

</details>

<details>
<summary><strong>Documentação e criação de skills</strong> · 3 skills</summary>

| Skill | Tarefa |
| --- | --- |
| [`project-documentation`](project-documentation/SKILL.md) | Identificar quais documentos mudam com o código e organizar o acervo. |
| [`tech-writer`](tech-writer/SKILL.md) | Redigir e revisar textos técnicos como READMEs, ADRs, PRDs e runbooks. |
| [`skill-engineering`](skill-engineering/SKILL.md) | Criar, avaliar e empacotar uma skill com referências e scripts próprios. |

</details>

## Como contribuir

Encontrou uma instrução desatualizada ou quer propor uma skill? O [guia de contribuição](CONTRIBUTING.md) explica como escolher o escopo, organizar os arquivos, testar o comportamento e enviar um pull request.

Para validar a estrutura do catálogo, execute na raiz do repositório com Python 3.9 ou superior.

```sh
python -I -B skill-engineering/scripts/validate_structure.py .
```

O resumo deve indicar `Gate 1 FAIL: 0`. Consulte os [testes, resultados e limitações](docs/validacao.md) para interpretar os avisos e saber o que já foi medido.

## Licença

[MIT](LICENSE) © 2026 [Wesley Oliveira Santos](https://github.com/wesleyosantos91).
