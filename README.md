# CatÃ¡logo de Agent Skills

50 Skills em pt-BR para agentes de cÃ³digo (Claude Code e outros compatÃ­veis com o padrÃ£o aberto [Agent Skills](https://agentskills.io/specification)): processo de engenharia, arquitetura, APIs, infraestrutura, Java, JVM, migraÃ§Ã£o e documentaÃ§Ã£o.

Autor: `wesleyosantos91` (campo `metadata.author` de cada Skill). Estado em 13/12/2026.

## Como usar

| Escopo | Onde colocar | Efeito |
| --- | --- | --- |
| Pessoal | `~/.claude/skills/<nome>/` | DisponÃ­vel em todos os seus projetos |
| Projeto | `.claude/skills/<nome>/` no repositÃ³rio | DisponÃ­vel para todos que usam o repositÃ³rio |

Copie a pasta inteira da Skill (com `references/`, `templates/` e `scripts/`, quando houver). O agente carrega no inÃ­cio sÃ³ o `name` e a `description` de cada Skill e lÃª o restante quando a tarefa casa com a descriÃ§Ã£o. TambÃ©m Ã© possÃ­vel chamar uma Skill pelo nome (`/java-api-first`). DocumentaÃ§Ã£o: https://code.claude.com/docs/en/skills.

## InventÃ¡rio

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

## ConvenÃ§Ãµes do catÃ¡logo

| Regra | Detalhe |
| --- | --- |
| Estrutura | `SKILL.md` obrigatÃ³rio; sÃ³ as pastas `references/`, `templates/`, `scripts/` e `assets/`; nada fora da pasta da Skill |
| Idioma | DocumentaÃ§Ã£o em pt-BR; nomes de comandos, APIs e propriedades como na fonte |
| Nome | kebab-case igual ao diretÃ³rio; prefixo de stack quando exclusiva (`java-`) |
| DescriÃ§Ã£o | ComeÃ§a com "Exclusiva para ..." ou "Independente de stack"; tem "Use ..." e "NÃ£o use ..." para separar gatilhos |
| Progressive disclosure | `SKILL.md` enxuto (objetivo, contrato de entrada, fluxo, regras, restriÃ§Ãµes, contrato de saÃ­da, tabela de referÃªncias); detalhe normativo em `references/` |
| Fontes | Cada referÃªncia termina com "Onde buscar quando esta referÃªncia nÃ£o cobre", apontando sÃ³ documentaÃ§Ã£o oficial |
| AutossuficiÃªncia | Nenhuma Skill depende de outra nem cita outra pelo nome |
| NÃ­vel de exigÃªncia | Norma (especificaÃ§Ã£o, lei, RFC) separada de convenÃ§Ã£o do catÃ¡logo |
| SeguranÃ§a | Nenhuma Skill autoriza commit, push, deploy, alteraÃ§Ã£o de produÃ§Ã£o ou procedimento intrusivo sem autorizaÃ§Ã£o explÃ­cita |

## ValidaÃ§Ã£o de qualidade e acurÃ¡cia (13/12/2026)

### O que foi executado

| VerificaÃ§Ã£o | Como | Resultado |
| --- | --- | --- |
| Estrutura de todas as Skills | `python -I -B skill-engineering/scripts/validate_structure.py .` | **50/50 PASS** no Gate 1 |
| Limites da especificaÃ§Ã£o | Auditoria dos frontmatters | DescriÃ§Ã£o mÃ¡xima 605 caracteres (limite 1024); `SKILL.md` mÃ¡ximo 140 linhas e ~2.541 tokens de corpo (recomendaÃ§Ã£o: menos de 5.000 tokens) |
| PadrÃ£o do catÃ¡logo | Prefixo, "Use", "NÃ£o use", "Onde buscar" em cada uma das 104 referÃªncias | 50/50 conformes |
| Links externos | 428 URLs distintas de todas as referÃªncias, por HTTP | 420 com 200; os 8 restantes conferidos Ã  mÃ£o: 2 falsos positivos (regex e host interno do compose), 1 modelo de URL (`/generations/<linha>`) e 5 sites que bloqueiam robÃ´s (`bugs.openjdk.org`, `genai.owasp.org`, `planalto.gov.br`), com conteÃºdo conferido por outro meio |
| Testes do repositÃ³rio de governanÃ§a | `python -I -m unittest discover -s tests` | 49 testes OK (inclui autossuficiÃªncia do catÃ¡logo e os scripts das Skills) |
| Exemplos executados | Docker e JDKs locais | Ver tabela abaixo |
| ColisÃ£o de gatilhos (estÃ¡tica) | Similaridade lexical TF-IDF entre cada prompt positivo e as 50 descriÃ§Ãµes | 268/500 (54%) dos positivos ficam mais prÃ³ximos da prÃ³pria Skill. Ã‰ sÃ³ um indicador de vizinhanÃ§a: o agente escolhe pelo sentido, nÃ£o por palavras. Ele mostrou conflitos reais, jÃ¡ corrigidos (ver abaixo) |
| Acionamento real (comportamental) | `claude plugin eval` | SÃ³ um **piloto** em 12/12/2026, com 2 Skills e 40 execuÃ§Ãµes (tabela abaixo). As outras 48 Skills **nÃ£o** foram executadas |

### Exemplos e afirmaÃ§Ãµes comprovados por execuÃ§Ã£o

| Skill | EvidÃªncia |
| --- | --- |
| `java-api-first` | Spring Boot 4.2.0 e Quarkus 4.0.2 com OpenAPI Generator 7.28.0 e Java 25: build Maven e Gradle 9.9.4, aplicaÃ§Ã£o no ar, POST 201 com `Location`, GET 200/404, entrada invÃ¡lida 400 (`application/problem+json` no Spring com `spring.mvc.problemdetails.enabled=true`) |
| `java-jvm-optimization` | Ergonomia do JDK 25 em containers com limites de Fargate (coletor e heap escolhidos); CPU shares ignorados; padrÃµes de flags via `-XX:+PrintFlagsFinal` nos JDKs 8, 11, 17, 21 e 25 |
| `java-jvm-diagnostics` | Impacto de cada comando `jcmd` lido do `help` da JVM; `OutOfMemoryError` de buffer direto reproduzido; deadlock detectado por `Thread.print`; NMT `baseline` e `summary.diff` |
| `local-environment` | Imagem `localstack/localstack:2026.11.3`: sai com cÃ³digo 55 sem `LOCALSTACK_AUTH_TOKEN`; tem `awslocal` e `python3`, nÃ£o tem `curl` nem `wget` (o healthcheck usa `python3`) |
| `java-concurrency`, `java-performance-testing` | Fatos de terceiros lidos no cÃ³digo-fonte: padrÃµes e profilers do JMH, mÃ©tricas do HikariCP, padrÃµes do consumidor Kafka |

### Piloto comportamental (12/12/2026, Claude Code 2.1.346)

| Skill | PrecisÃ£o | Recall | AcurÃ¡cia |
| --- | --- | --- | --- |
| `code-review` | 100% | 66,7% | 80,0% |
| `semantic-commit` | 100% | 75,0% | 85,0% |
| Total (40 execuÃ§Ãµes, US$ 5,02) | 100% | 70,8% | 82,5% |

Leitura: nenhuma ativaÃ§Ã£o indevida; as falhas sÃ£o prompts curtos ou implÃ­citos ("Commite isso.", "O que vocÃª acha desse cÃ³digo?") que nÃ£o acionaram a Skill.

### Conflitos de gatilho encontrados e corrigidos nesta validaÃ§Ã£o

- `performance-optimization` reivindicava GC, JFR, virtual threads, CDS/AOT e Spring Boot Ã— Quarkus, agora cobertos pelas Skills Java: a descriÃ§Ã£o passou a excluÃ­-los.
- `java-stack-patterns` listava virtual threads e structured concurrency: passaram a ser de `java-concurrency`.
- `dependency-upgrade` Ã— `java-*-migration`: saltos de versÃ£o maior do JDK, Spring Boot, Quarkus e Jakarta EE ficam nas Skills de migraÃ§Ã£o.
- `rest-api-contract` Ã— `java-api-first`; `project-documentation` Ã— `tech-writer`; `systematic-debugging` Ã— `java-jvm-diagnostics`: casos de "NÃ£o use" separam as responsabilidades.
- CenÃ¡rios de avaliaÃ§Ã£o antigos que esperavam a Skill errada foram trocados.

### Vai ser efetiva?

| Aspecto | AvaliaÃ§Ã£o | Base |
| --- | --- | --- |
| Estrutura e carregamento | Alta confianÃ§a | 50/50 PASS; tudo dentro dos limites da especificaÃ§Ã£o |
| AcurÃ¡cia tÃ©cnica do conteÃºdo | Alta nas Skills com evidÃªncia executada; boa nas demais | Fontes oficiais com links conferidos; afirmaÃ§Ãµes sem fonte foram removidas ou marcadas "confirme na versÃ£o" |
| PrecisÃ£o de acionamento (nÃ£o disparar Ã  toa) | ProvÃ¡vel alta | Piloto com 100% de precisÃ£o; casos de "NÃ£o use" em todas as descriÃ§Ãµes |
| Recall (disparar quando deve) | **NÃ£o comprovado** para 48 Skills | No piloto, prompts curtos ou implÃ­citos falharam (recall de 70,8%). Pedido explÃ­cito ou `/nome-da-skill` contorna |
| FamÃ­lias com maior risco de confusÃ£o | MigraÃ§Ã£o Java (JDK Ã— Spring Boot Ã— Jakarta Ã— Quarkus Ã— framework); otimizaÃ§Ã£o Ã— diagnÃ³stico da JVM; documentaÃ§Ã£o Ã— redaÃ§Ã£o | VizinhanÃ§a lexical e sobreposiÃ§Ã£o de domÃ­nio |

ConclusÃ£o: o catÃ¡logo estÃ¡ estruturalmente correto, com conteÃºdo verificado e responsabilidades separadas. A eficÃ¡cia de acionamento sÃ³ estÃ¡ medida para 2 Skills. Antes de declarar o catÃ¡logo efetivo, rode a suÃ­te comportamental.

## Como reproduzir a validaÃ§Ã£o

```bash
# estrutura (neste repositÃ³rio)
python -I -B skill-engineering/scripts/validate_structure.py .

# governanÃ§a e cenÃ¡rios (repositÃ³rio skills-governance, ao lado deste)
cd ../skills-governance
python -I -m unittest discover -s tests
python -I -B evals/triggers/build_sets.py ../skills /tmp/suite --split eval   # gera a suÃ­te; nÃ£o executa
claude plugin eval /tmp/suite --json > resultado.json                         # executa e consome crÃ©ditos
python -I -B evals/triggers/analyze.py resultado.json /tmp/suite/manifest.json relatorio.md
```

A suÃ­te tem 1.000 casos (20 por Skill: 10 positivos, 7 negativos e 3 ambÃ­guos) e um split de avaliaÃ§Ã£o de cerca de 40%. No custo do piloto (cerca de US$ 0,125 por execuÃ§Ã£o), uma rodada completa custa perto de US$ 125, e sÃ³ o split de avaliaÃ§Ã£o, cerca de US$ 50. HÃ¡ tambÃ©m 36 cenÃ¡rios comportamentais de JVM em `evals/behavior/jvm-scenarios.md` para avaliaÃ§Ã£o por rubrica.

## LimitaÃ§Ãµes conhecidas

- Escopo Java atÃ© o JDK 25 (LTS); recursos do 26 em diante ficam fora.
- `-XX:SoftMaxHeapSize`: semÃ¢ntica nÃ£o confirmada em fonte oficial acessÃ­vel (marcada "confirme na documentaÃ§Ã£o").
- Jakarta EE 8 e 9: mÃ­nimo de Java SE nÃ£o exposto na pÃ¡gina oficial (marcado "confira na pÃ¡gina").
- OpenAPI 3.1 no OpenAPI Generator Ã© suporte beta; extensÃ£o Quarkiverse de servidor para Quarkus 4 sÃ³ em Beta na data.
- LocalStack: o plano gratuito (Hobby) proÃ­be uso comercial; o healthcheck em `python3` nÃ£o foi executado contra uma instÃ¢ncia licenciada.
- VersÃµes citadas (Spring Boot 4.2.0, Quarkus 4.0.2, OpenAPI Generator 7.28.0, LocalStack 2026.11.3, JMH 1.37) sÃ£o as mais recentes em 13/12/2026 e envelhecem: cada referÃªncia indica onde conferir.
