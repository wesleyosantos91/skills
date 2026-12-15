# Agent Skills para engenharia de software

**50 skills em português** para mapear projetos, revisar APIs, investigar falhas na JVM e conduzir entregas com o [Claude Code](https://code.claude.com/docs/en/skills) ou o [Codex](https://developers.openai.com/codex/skills/). Cada skill segue o padrão [Agent Skills](https://agentskills.io/specification) e pode ser instalada separadamente.

Você também pode usar os **27 modelos** e **4 scripts** sem um agente. Explore o [modelo de decisão arquitetural](architecture-decision/templates/adr.md), o [runbook de operação](observability-design/templates/runbook.md) e o [verificador de compatibilidade Avro](kafka-avro-schema-evolution/scripts/check_avro_compat.py).

**[Instalação](#instalação)** · **[Exemplo de uso](#exemplo-de-uso)** · **[Catálogo](#catálogo)** · **[Validação](docs/validacao.md)** · **[Como contribuir](#como-contribuir)** · **[Licença MIT](LICENSE)**

## Instalação

Experimente a [`project-discovery`](project-discovery/SKILL.md) para conhecer um repositório antes de fazer a primeira alteração. Com o Git instalado, clone o catálogo fora do projeto que você quer mapear.

```sh
git clone https://github.com/wesleyosantos91/skills.git
cd skills
```

Copie a pasta inteira da skill, incluindo referências, modelos e scripts, para um dos diretórios abaixo. Para compartilhar com a equipe, use o caminho relativo à raiz do projeto e versione a pasta copiada.

| Agente | Só para você | No projeto | Como chamar no chat |
| --- | --- | --- | --- |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` | `/project-discovery` |
| Codex CLI ou extensão da IDE | `~/.agents/skills/` | `.agents/skills/` | `$project-discovery` |

Na raiz do catálogo, escolha o seu terminal. Os dois exemplos instalam a skill para uso pessoal no Claude Code. **Para o Codex, troque `.claude` por `.agents`**.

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

Abra uma sessão do agente no projeto que deseja conhecer. No Claude Code, envie o pedido abaixo. No Codex, comece com `$project-discovery`.

```text
/project-discovery Mapeie os módulos, os pontos de entrada e os comandos
de teste deste projeto. Cite os arquivos que sustentam cada conclusão.
Mostre o resultado no chat, sem alterar arquivos nem executar o build.
```

O resultado esperado é um [mapa do projeto](project-discovery/templates/project-map.md) que separa fatos, inferências e perguntas em aberto. Se o agente não encontrar a skill, confira se `SKILL.md` está diretamente em `skills/project-discovery/` e abra uma nova sessão.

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
<summary><strong>Arquitetura e APIs</strong> · 6 skills</summary>

| Skill | Tarefa |
| --- | --- |
| [`architecture-decision`](architecture-decision/SKILL.md) | Comparar alternativas, documentar a decisão em ADR e desenhar visões C4. |
| [`architecture-guard`](architecture-guard/SKILL.md) | Verificar limites entre módulos e a direção das dependências. |
| [`rest-api-contract`](rest-api-contract/SKILL.md) | Definir rotas, respostas de erro e regras de compatibilidade de uma API REST. |
| [`http-idempotency`](http-idempotency/SKILL.md) | Tratar repetições e requisições simultâneas em operações de escrita. |
| [`contract-testing`](contract-testing/SKILL.md) | Testar se produtores e consumidores respeitam o contrato de uma API ou evento. |
| [`resilience-patterns`](resilience-patterns/SKILL.md) | Escolher limites de tempo, políticas de repetição e circuit breakers. |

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
<summary><strong>Java, JVM e desempenho</strong> · 8 skills</summary>

| Skill | Tarefa |
| --- | --- |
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

1. Escolha uma tarefa com escopo claro. Ao criar uma skill, use o [modelo de `SKILL.md`](skill-engineering/templates/skill-template.md) e o mesmo nome em `kebab-case` na pasta e no campo `name`.
2. Escreva em português. Explique na `description` quando usar a skill e quando outra abordagem é mais adequada. Mantenha os recursos na própria pasta, conforme o [contrato estrutural](skill-engineering/references/structural-contract.md).
3. Atualize o [catálogo](#catálogo) e valide a estrutura na raiz do repositório com Python 3.9 ou superior. O [validador](skill-engineering/scripts/validate_structure.py) usa apenas a biblioteca padrão.

```sh
python -I -B skill-engineering/scripts/validate_structure.py .
```

O resumo deve indicar `Gate 1 FAIL: 0`. No pull request, inclua um pedido que deveria acionar a skill, outro fora do escopo e o resultado da validação. Consulte os [testes, resultados e limitações](docs/validacao.md) para saber o que já foi medido.

## Licença

[MIT](LICENSE) © 2026 [Wesley Oliveira Santos](https://github.com/wesleyosantos91).
