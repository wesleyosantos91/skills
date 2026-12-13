# Catálogo de Agent Skills

50 Skills em pt-BR para agentes de código (Claude Code e outros compatíveis com o padrão aberto [Agent Skills](https://agentskills.io/specification)): processo de engenharia, arquitetura, APIs, infraestrutura, Java, JVM, migração e documentação.

Autor: `wesleyosantos91` (campo `metadata.author` de cada Skill). Estado em 13/12/2026.

## Como usar

| Escopo | Onde colocar | Efeito |
| --- | --- | --- |
| Pessoal | `~/.claude/skills/<nome>/` | Disponível em todos os seus projetos |
| Projeto | `.claude/skills/<nome>/` no repositório | Disponível para todos que usam o repositório |

Copie a pasta inteira da Skill (com `references/`, `templates/` e `scripts/`, quando houver). O agente carrega no início só o `name` e a `description` de cada Skill e lê o restante quando a tarefa casa com a descrição. Também é possível chamar uma Skill pelo nome (`/java-api-first`). Documentação: https://code.claude.com/docs/en/skills.

## Inventário

### Produto, planejamento e entrega

| Skill | Quando usar | Referências |
| --- | --- | --- |
| [`project-discovery`](project-discovery/SKILL.md) | Use no início de trabalho em repositório não mapeado ou com mapa desatualizado. | 1 |
| [`product-requirements`](product-requirements/SKILL.md) | Use quando pedirem PRD, requisitos de produto, discovery, MVP ou revisão de PRD. | 1 |
| [`spec-driven-development`](spec-driven-development/SKILL.md) | Use quando uma demanda precisar virar especificação, ou para validar se código e spec estão alinhados. | 1 |
| [`implementation-planning`](implementation-planning/SKILL.md) | Use para mudanças não triviais, features novas, correções em vários arquivos ou refatorações. | 1 |
| [`plan-execution`](plan-execution/SKILL.md) | Use em entregas com várias tarefas ou várias sessões. | 1 |
| [`feature-delivery`](feature-delivery/SKILL.md) | Use para criar ou evoluir uma feature, implementar um requisito, corrigir o comportamento de uma funcionalidade ou validar critérios de aceitação de ponta a ponta. | 3 |
| [`change-impact-analysis`](change-impact-analysis/SKILL.md) | Use quando a mudança tocar contrato, modelo de dados, mensageria, infraestrutura da aplicação ou fluxo crítico. | 1 |
| [`tech-debt-assessment`](tech-debt-assessment/SKILL.md) | Use quando pedirem avaliação de débito técnico ou plano de melhoria. | 1 |
| [`lessons-learned`](lessons-learned/SKILL.md) | Use ao fim de tarefa que revelou algo inesperado, depois de uma correção do usuário, quando a mesma falha se repetir ou quando uma regra se mostrou ambígua. | 1 |

### Qualidade e fluxo de código

| Skill | Quando usar | Referências |
| --- | --- | --- |
| [`tdd-workflow`](tdd-workflow/SKILL.md) | Use ao implementar regra de negócio, critério BDD, correção de defeito ou contrato HTTP. | 1 |
| [`code-review`](code-review/SKILL.md) | Use ao revisar mudanças próprias ou de terceiros, analisar a qualidade de um código existente ou revisar um pipeline de CI/CD. | 3 |
| [`code-simplification`](code-simplification/SKILL.md) | Use na fase de refatoração do TDD, depois que uma feature funciona, ou quando uma revisão apontar duplicação ou abstração desnecessária. | 1 |
| [`systematic-debugging`](systematic-debugging/SKILL.md) | Use quando uma verificação der FAIL, um bug for reportado ou houver incidente. | 2 |
| [`verification-before-completion`](verification-before-completion/SKILL.md) | Use antes de qualquer relatório final, pedido de revisão ou mudança de estado de uma entrega. | 1 |
| [`semantic-commit`](semantic-commit/SKILL.md) | Use ao criar, sugerir, revisar ou corrigir mensagem de commit, ou ao dividir mudanças em commits. | 1 |
| [`git-delivery`](git-delivery/SKILL.md) | Use ao pedir mensagem de commit, commitar, abrir ou atualizar um PR, ou perguntar "posso abrir o PR?". | 1 |
| [`dependency-upgrade`](dependency-upgrade/SKILL.md) | Use quando pedirem upgrade, houver vulnerabilidade conhecida ou fim de suporte. | 1 |
| [`performance-optimization`](performance-optimization/SKILL.md) | Use quando houver problema ou requisito de desempenho, mudança em caminho quente ou decisão que dependa de desempenho. | 3 |
| [`security-review`](security-review/SKILL.md) | Use antes de entregar mudanças com entrada externa, autenticação, SQL, logs, dados pessoais, dependências novas ou ferramentas de terceiros. | 3 |

### Arquitetura, APIs e integração

| Skill | Quando usar | Referências |
| --- | --- | --- |
| [`architecture-decision`](architecture-decision/SKILL.md) | Use quando uma mudança exigir escolher tecnologia, padrão ou estrutura, contrariar um ADR, desenhar um sistema novo ou revisar uma arquitetura. | 4 |
| [`architecture-guard`](architecture-guard/SKILL.md) | Use ao revisar mudança que cria pacote, módulo ou dependência nova, ou ao adotar testes de arquitetura. | 1 |
| [`rest-api-contract`](rest-api-contract/SKILL.md) | Use ao criar ou alterar endpoint, request, response ou tratamento de erros HTTP. | 3 |
| [`http-idempotency`](http-idempotency/SKILL.md) | Use ao criar ou revisar POST ou PATCH que não pode duplicar efeito (pagamento, pedido, proposta). | 1 |
| [`contract-testing`](contract-testing/SKILL.md) | Use ao expor ou consumir API entre times, ao mudar resposta ou evento publicado, ou quando o contrato só existe em documento. | 1 |
| [`resilience-patterns`](resilience-patterns/SKILL.md) | Use ao integrar serviço externo, investigar tempestade de retries ou cascata de falhas. | 1 |
| [`messaging-integration`](messaging-integration/SKILL.md) | Use ao criar ou alterar produtor ou consumidor de mensagens, tópicos, filas ou fan-out. | 4 |
| [`transactional-outbox-inbox`](transactional-outbox-inbox/SKILL.md) | Use ao publicar eventos a partir de uma transação de banco ou ao garantir efeito único no consumidor. | 2 |
| [`kafka-avro-schema-evolution`](kafka-avro-schema-evolution/SKILL.md) | Use ao criar ou alterar um . | 1 |
| [`database-migration`](database-migration/SKILL.md) | Use ao criar ou alterar tabela, coluna, índice, constraint ou migração de dados. | 3 |

### Infraestrutura e operação

| Skill | Quando usar | Referências |
| --- | --- | --- |
| [`container-image`](container-image/SKILL.md) | Use ao criar ou otimizar Dockerfile, reduzir imagem, acelerar inicialização ou revisar segurança de contêiner. | 2 |
| [`local-environment`](local-environment/SKILL.md) | Use ao configurar ou consertar ambiente local, subir dependências para testes ou emular serviços AWS com LocalStack. | 2 |
| [`terraform-module`](terraform-module/SKILL.md) | Use ao criar ou alterar infraestrutura como código em Terraform. | 1 |
| [`observability-design`](observability-design/SKILL.md) | Use ao criar ou alterar fluxo crítico, definir SLO ou alerta, preparar um serviço para produção ou quando faltou sinal num incidente. | 4 |
| [`observability-as-code`](observability-as-code/SKILL.md) | Use ao criar, mudar ou aplicar recursos de observabilidade por arquivo, API, Terraform ou MCP. | 2 |

### Java: código, qualidade e APIs

| Skill | Quando usar | Referências |
| --- | --- | --- |
| [`java-stack-patterns`](java-stack-patterns/SKILL.md) | Use ao escrever ou revisar código Java nesses frameworks ou iniciar um projeto Java. | 5 |
| [`java-quality-gates`](java-quality-gates/SKILL.md) | Use ao rodar ou relatar os gates Java, analisar mutantes sobreviventes, adotar os gates num projeto Java ou ajustar sua configuração. | 2 |
| [`java-api-first`](java-api-first/SKILL.md) | Use ao criar ou migrar API Java contract-first ou configurar geração de código a partir de OpenAPI. | 3 |
| [`java-concurrency`](java-concurrency/SKILL.md) | Use ao escrever ou revisar código com threads, estado compartilhado ou paralelismo, ou ao avaliar virtual threads. | 3 |

### Java: JVM e desempenho

| Skill | Quando usar | Referências |
| --- | --- | --- |
| [`java-jvm-internals`](java-jvm-internals/SKILL.md) | Use para entender ou ensinar o comportamento do runtime, ou embasar uma decisão. | 3 |
| [`java-jvm-optimization`](java-jvm-optimization/SKILL.md) | Use para reduzir CPU, memória, latência, startup ou custo de uma aplicação Java, ou revisar flags e limites de container. | 6 |
| [`java-jvm-diagnostics`](java-jvm-diagnostics/SKILL.md) | Use quando algo já está errado. | 4 |
| [`java-performance-testing`](java-performance-testing/SKILL.md) | Use para medir, comparar ou criar teste de desempenho Java. | 3 |

### Java: migração

| Skill | Quando usar | Referências |
| --- | --- | --- |
| [`java-jdk-migration`](java-jdk-migration/SKILL.md) | Use ao subir ou avaliar a versão do Java de um projeto. | 2 |
| [`java-spring-boot-migration`](java-spring-boot-migration/SKILL.md) | Use ao subir a versão maior do Spring Boot ou avaliar o impacto dela. | 1 |
| [`java-jakarta-migration`](java-jakarta-migration/SKILL.md) | Use ao migrar código Java EE ou ao subir a versão do Jakarta EE. | 1 |
| [`java-quarkus-migration`](java-quarkus-migration/SKILL.md) | Use ao subir a versão do Quarkus ou avaliar o impacto. | 1 |
| [`java-framework-migration`](java-framework-migration/SKILL.md) | Use ao considerar ou executar troca de framework Java. | 2 |

### Documentação

| Skill | Quando usar | Referências |
| --- | --- | --- |
| [`project-documentation`](project-documentation/SKILL.md) | Use quando a tarefa envolver documentação ou quando código, comportamento, configuração ou comandos mudarem. | 1 |
| [`tech-writer`](tech-writer/SKILL.md) | Use ao revisar ou melhorar a redação de um texto técnico ou definir um guia de estilo. | 2 |

### Engenharia de Skills

| Skill | Quando usar | Referências |
| --- | --- | --- |
| [`skill-engineering`](skill-engineering/SKILL.md) | Use ao criar uma Skill, revisar ou auditar Skills existentes, consolidar Skills duplicadas, ajustar description ou estrutura, ou validar um pacote antes de distribuir. | 5 |

## Convenções do catálogo

| Regra | Detalhe |
| --- | --- |
| Estrutura | `SKILL.md` obrigatório; só as pastas `references/`, `templates/`, `scripts/` e `assets/`; nada fora da pasta da Skill |
| Idioma | Documentação em pt-BR; nomes de comandos, APIs e propriedades como na fonte |
| Nome | kebab-case igual ao diretório; prefixo de stack quando exclusiva (`java-`) |
| Descrição | Começa com "Exclusiva para ..." ou "Independente de stack"; tem "Use ..." e "Não use ..." para separar gatilhos |
| Progressive disclosure | `SKILL.md` enxuto (objetivo, contrato de entrada, fluxo, regras, restrições, contrato de saída, tabela de referências); detalhe normativo em `references/` |
| Fontes | Cada referência termina com "Onde buscar quando esta referência não cobre", apontando só documentação oficial |
| Autossuficiência | Nenhuma Skill depende de outra nem cita outra pelo nome |
| Nível de exigência | Norma (especificação, lei, RFC) separada de convenção do catálogo |
| Segurança | Nenhuma Skill autoriza commit, push, deploy, alteração de produção ou procedimento intrusivo sem autorização explícita |

## Validação de qualidade e acurácia (13/12/2026)

### O que foi executado

| Verificação | Como | Resultado |
| --- | --- | --- |
| Estrutura de todas as Skills | `python -I -B skill-engineering/scripts/validate_structure.py .` | **50/50 PASS** no Gate 1 |
| Limites da especificação | Auditoria dos frontmatters | Descrição máxima 605 caracteres (limite 1024); `SKILL.md` máximo 140 linhas e ~2.541 tokens de corpo (recomendação: menos de 5.000 tokens) |
| Padrão do catálogo | Prefixo, "Use", "Não use", "Onde buscar" em cada uma das 104 referências | 50/50 conformes |
| Links externos | 428 URLs distintas de todas as referências, por HTTP | 420 com 200; os 8 restantes conferidos à mão: 2 falsos positivos (regex e host interno do compose), 1 modelo de URL (`/generations/<linha>`) e 5 sites que bloqueiam robôs (`bugs.openjdk.org`, `genai.owasp.org`, `planalto.gov.br`), com conteúdo conferido por outro meio |
| Testes do repositório de governança | `python -I -m unittest discover -s tests` | 49 testes OK (inclui autossuficiência do catálogo e os scripts das Skills) |
| Exemplos executados | Docker e JDKs locais | Ver tabela abaixo |
| Colisão de gatilhos (estática) | Similaridade lexical TF-IDF entre cada prompt positivo e as 50 descrições | 268/500 (54%) dos positivos ficam mais próximos da própria Skill. É só um indicador de vizinhança: o agente escolhe pelo sentido, não por palavras. Ele mostrou conflitos reais, já corrigidos (ver abaixo) |
| Acionamento real (comportamental) | `claude plugin eval` | Só um **piloto** em 12/12/2026, com 2 Skills e 40 execuções (tabela abaixo). As outras 48 Skills **não** foram executadas |

### Exemplos e afirmações comprovados por execução

| Skill | Evidência |
| --- | --- |
| `java-api-first` | Spring Boot 4.2.0 e Quarkus 4.0.2 com OpenAPI Generator 7.28.0 e Java 25: build Maven e Gradle 9.9.4, aplicação no ar, POST 201 com `Location`, GET 200/404, entrada inválida 400 (`application/problem+json` no Spring com `spring.mvc.problemdetails.enabled=true`) |
| `java-jvm-optimization` | Ergonomia do JDK 25 em containers com limites de Fargate (coletor e heap escolhidos); CPU shares ignorados; padrões de flags via `-XX:+PrintFlagsFinal` nos JDKs 8, 11, 17, 21 e 25 |
| `java-jvm-diagnostics` | Impacto de cada comando `jcmd` lido do `help` da JVM; `OutOfMemoryError` de buffer direto reproduzido; deadlock detectado por `Thread.print`; NMT `baseline` e `summary.diff` |
| `local-environment` | Imagem `localstack/localstack:2026.11.3`: sai com código 55 sem `LOCALSTACK_AUTH_TOKEN`; tem `awslocal` e `python3`, não tem `curl` nem `wget` (o healthcheck usa `python3`) |
| `java-concurrency`, `java-performance-testing` | Fatos de terceiros lidos no código-fonte: padrões e profilers do JMH, métricas do HikariCP, padrões do consumidor Kafka |

### Piloto comportamental (12/12/2026, Claude Code 2.1.346)

| Skill | Precisão | Recall | Acurácia |
| --- | --- | --- | --- |
| `code-review` | 100% | 66,7% | 80,0% |
| `semantic-commit` | 100% | 75,0% | 85,0% |
| Total (40 execuções, US$ 5,02) | 100% | 70,8% | 82,5% |

Leitura: nenhuma ativação indevida; as falhas são prompts curtos ou implícitos ("Commite isso.", "O que você acha desse código?") que não acionaram a Skill.

### Conflitos de gatilho encontrados e corrigidos nesta validação

- `performance-optimization` reivindicava GC, JFR, virtual threads, CDS/AOT e Spring Boot × Quarkus, agora cobertos pelas Skills Java: a descrição passou a excluí-los.
- `java-stack-patterns` listava virtual threads e structured concurrency: passaram a ser de `java-concurrency`.
- `dependency-upgrade` × `java-*-migration`: saltos de versão maior do JDK, Spring Boot, Quarkus e Jakarta EE ficam nas Skills de migração.
- `rest-api-contract` × `java-api-first`; `project-documentation` × `tech-writer`; `systematic-debugging` × `java-jvm-diagnostics`: casos de "Não use" separam as responsabilidades.
- Cenários de avaliação antigos que esperavam a Skill errada foram trocados.

### Vai ser efetiva?

| Aspecto | Avaliação | Base |
| --- | --- | --- |
| Estrutura e carregamento | Alta confiança | 50/50 PASS; tudo dentro dos limites da especificação |
| Acurácia técnica do conteúdo | Alta nas Skills com evidência executada; boa nas demais | Fontes oficiais com links conferidos; afirmações sem fonte foram removidas ou marcadas "confirme na versão" |
| Precisão de acionamento (não disparar à toa) | Provável alta | Piloto com 100% de precisão; casos de "Não use" em todas as descrições |
| Recall (disparar quando deve) | **Não comprovado** para 48 Skills | No piloto, prompts curtos ou implícitos falharam (recall de 70,8%). Pedido explícito ou `/nome-da-skill` contorna |
| Famílias com maior risco de confusão | Migração Java (JDK × Spring Boot × Jakarta × Quarkus × framework); otimização × diagnóstico da JVM; documentação × redação | Vizinhança lexical e sobreposição de domínio |

Conclusão: o catálogo está estruturalmente correto, com conteúdo verificado e responsabilidades separadas. A eficácia de acionamento só está medida para 2 Skills. Antes de declarar o catálogo efetivo, rode a suíte comportamental.

## Como reproduzir a validação

```bash
# estrutura (neste repositório)
python -I -B skill-engineering/scripts/validate_structure.py .

# governança e cenários (repositório skills-governance, ao lado deste)
cd ../skills-governance
python -I -m unittest discover -s tests
python -I -B evals/triggers/build_sets.py ../skills /tmp/suite --split eval   # gera a suíte (405 casos); não executa
claude plugin eval /tmp/suite --runs 1 --ablation none --max-cost-usd 60 --json resultado.json   # executa e consome créditos
python -I -B evals/triggers/analyze.py resultado.json /tmp/suite/manifest.json relatorio.md
```

A suíte tem 1.000 casos (20 por Skill: 10 positivos, 7 negativos e 3 ambíguos); o split de avaliação gerado tem 405. No custo do piloto (cerca de US$ 0,125 por execução), uma execução por caso custa perto de US$ 125 na suíte completa e US$ 50 no split de avaliação. Sem `--runs 1 --ablation none`, o `claude plugin eval` faz 3 execuções por caso e acrescenta um braço sem plugin, multiplicando o custo. Há também 36 cenários comportamentais de JVM em `evals/behavior/jvm-scenarios.md` para avaliação por rubrica.

## Limitações conhecidas

- Escopo Java até o JDK 25 (LTS); recursos do 26 em diante ficam fora.
- `-XX:SoftMaxHeapSize`: semântica não confirmada em fonte oficial acessível (marcada "confirme na documentação").
- Jakarta EE 8 e 9: mínimo de Java SE não exposto na página oficial (marcado "confira na página").
- OpenAPI 3.1 no OpenAPI Generator é suporte beta; extensão Quarkiverse de servidor para Quarkus 4 só em Beta na data.
- LocalStack: o plano gratuito (Hobby) proíbe uso comercial; o healthcheck em `python3` não foi executado contra uma instância licenciada.
- Versões citadas (Spring Boot 4.2.0, Quarkus 4.0.2, OpenAPI Generator 7.28.0, LocalStack 2026.11.3, JMH 1.37) são as mais recentes em 13/12/2026 e envelhecem: cada referência indica onde conferir.
