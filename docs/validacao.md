# Validação do catálogo

[Voltar ao catálogo](../README.md#catálogo)

O validador local confere a estrutura das pastas, os metadados e os caminhos dos recursos. Para saber se o agente escolhe a skill certa e se a resposta atende ao pedido, é preciso avaliar esses dois comportamentos separadamente.

## Verificação local

Execute na raiz do catálogo com Python 3.9 ou superior. O [script](../skill-engineering/scripts/validate_structure.py) usa a biblioteca padrão e só lê os arquivos.

```sh
python -I -B skill-engineering/scripts/validate_structure.py .
```

Para validar uma única skill, substitua o ponto pelo nome da pasta. Use `--format json` para processar o relatório. O código de saída `0` admite avisos. Com `--strict`, um aviso também faz o comando retornar `1`.

### Resultados de 14 de dezembro de 2026

| Verificação | Resultado |
| --- | --- |
| Estrutura | 50 de 50 skills passaram no Gate 1. |
| Tamanho das descrições | `code-review` tem 745 caracteres e `semantic-commit` tem 731. Ambas ultrapassam o alerta local de 700 e respeitam o limite de 1.024 da [especificação](https://agentskills.io/specification). |
| Governança | 49 testes passaram na suíte externa. Ela verifica a independência das skills e o comportamento dos scripts. |
| Geração dos cenários | O gerador selecionou 406 casos para `eval`. A geração não executa os pedidos no agente. |

## Avaliações de acionamento

Em 12 de dezembro de 2026, o piloto com Claude Code 2.1.346 avaliou 20 pedidos por skill. A **precisão** é a proporção de ativações corretas entre todas as ativações. O **recall** é a proporção de ativações esperadas que ocorreram. A **acurácia** considera todos os pedidos, inclusive aqueles em que a skill deveria permanecer inativa.

| Skill | Ativações corretas | Ativações indevidas | Ativações ausentes | Precisão | Recall | Acurácia |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [`code-review`](../code-review/SKILL.md) | 8 | 0 | 4 | 100% | 66,7% | 80,0% |
| [`semantic-commit`](../semantic-commit/SKILL.md) | 9 | 0 | 3 | 100% | 75,0% | 85,0% |
| **Total** | **17** | **0** | **7** | **100%** | **70,8%** | **82,5%** |

O piloto custou US$ 5,02. Perguntas curtas como “O que você acha desse código?” estiveram entre as sete falhas. Quando a escolha importar, mencione a skill pelo nome no chat.

Em outra rodada, em 13 de dezembro, a `semantic-commit` acertou 59 de 60 casos. A precisão foi de 100%, o recall de 97,2% e a acurácia de 98,3%. O limite inferior unilateral de 95% de confiança para a acurácia foi de 92,3%.

**Limite da amostra.** Só essas duas skills têm resultados válidos de acionamento no histórico avaliado. Não extrapole os números para as outras 48 skills ou para outros agentes.

### Comparação das descrições

Em uma análise estática anterior, a descrição da skill esperada foi a mais próxima do pedido em 268 de 500 casos positivos (54%), segundo a similaridade TF-IDF. Essa análise ajudou a separar responsabilidades nas descrições.

| Dúvida | Como escolher |
| --- | --- |
| Desempenho ou falha na JVM | Comece com `java-jvm-diagnostics` para um incidente, `java-jvm-optimization` para ajustes da JVM e `performance-optimization` para o desempenho do fluxo completo. |
| Concorrência ou padrões de código | Use `java-concurrency` para virtual threads e estado compartilhado. Consulte `java-stack-patterns` para convenções de linguagem e framework. |
| Dependência ou plataforma | Use `dependency-upgrade` para dependências e plugins. Para mudar de JDK, Spring Boot, Jakarta EE ou Quarkus, consulte as skills de migração. |
| Contrato ou geração de código | Desenhe a interface HTTP com `rest-api-contract` e gere código Java a partir do OpenAPI com `java-api-first`. |
| Acervo ou texto | Use `project-documentation` para organizar o acervo e `tech-writer` para redigir ou revisar um texto. |

## Avaliação editorial da tech-writer

O piloto de 13 de dezembro comparou as versões 1.0.0 e 1.1.0 da [`tech-writer`](../tech-writer/SKILL.md) em 16 cenários sintéticos. A versão 1.1.0 avaliada ampliou de 2 para 10 as referências da skill, passando o catálogo de 104 para 112 referências. Confira o campo `metadata.version` para identificar a versão instalada.

Um agente avaliador independente verificou dois critérios por cenário, seguindo o método do [Skill Creator da Anthropic](https://github.com/anthropics/skills/tree/main/skills/skill-creator).

| Documento | Cenários | Critérios atendidos em 1.0.0 | Critérios atendidos em 1.1.0 |
| --- | ---: | ---: | ---: |
| README | 8 | 16/16 | 16/16 |
| ADR | 5 | 10/10 | 10/10 |
| PRD | 3 | 5/6 | 6/6 |
| **Total** | **16** | **31/32** | **32/32** |

A diferença foi a presença de identificadores estáveis para requisitos não funcionais no PRD. O resultado reúne duas rodadas, com repetição de oito casos de README e de um ADR. Uma verificação separada confirmou 32 links nos destinos previstos.

A falta de cota bloqueou as 20 tentativas de medir o acionamento da `tech-writer`. Elas ficaram fora das métricas. Antes de repetir a avaliação, confira se os casos negativos de README, ADR e PRD correspondem ao escopo da versão em teste.

## Evidências técnicas anteriores

O levantamento de 13 de dezembro de 2026 registrou as verificações abaixo. As versões identificam o ambiente daquela rodada. Consulte as fontes em `references/` antes de aplicar os exemplos a outras versões.

| Área | Evidência registrada |
| --- | --- |
| [API-first em Java](../java-api-first/SKILL.md) | Spring Boot 4.2.0 e Quarkus 4.0.2 com OpenAPI Generator 7.28.0 e Java 25. A rodada cobriu builds Maven e Gradle 9.9.4, POST 201 com `Location`, GET 200 e 404 e entrada inválida 400. No Spring, `spring.mvc.problemdetails.enabled=true` habilitou `application/problem+json`. |
| [Otimização da JVM](../java-jvm-optimization/SKILL.md) | A rodada verificou a escolha de coletor e heap no JDK 25 com limites de contêiner do Fargate. A JVM ignorou os pesos de CPU (CPU shares) nesse cenário. Os testes também examinaram os valores de `-XX:+PrintFlagsFinal` nos JDKs 8, 11, 17, 21 e 25. |
| [Diagnóstico da JVM](../java-jvm-diagnostics/SKILL.md) | A rodada reproduziu falta de memória em buffer direto, detectou deadlock com `Thread.print` e comparou `baseline` e `summary.diff` do Native Memory Tracking. A classificação do impacto de cada comando veio do `help` do `jcmd`. |
| [Ambiente local](../local-environment/SKILL.md) | A imagem `localstack/localstack:2026.11.3` saiu com código 55 sem `LOCALSTACK_AUTH_TOKEN`. A imagem incluía `awslocal` e `python3`. Faltavam `curl` e `wget`. O teste de saúde em Python ficou pendente em uma instância licenciada. |
| [Concorrência](../java-concurrency/SKILL.md) e [desempenho](../java-performance-testing/SKILL.md) | A revisão consultou o código-fonte do JMH 1.37, do HikariCP e do consumidor Kafka para conferir configurações, métricas e ferramentas de análise. |

Na auditoria inicial, 420 de 428 URLs externas retornaram HTTP 200. As oito restantes passaram por revisão manual. A revisão da `tech-writer` verificou 93 URLs com HTTP 200. Pode haver sobreposição entre os conjuntos.

As referências de JVM cobrem até o JDK 25. Na versão alvo, confira a semântica de `-XX:SoftMaxHeapSize`, o Java SE mínimo para Jakarta EE 8 e 9, o suporte a OpenAPI 3.1 no gerador e a disponibilidade da extensão de servidor Quarkiverse para Quarkus 4. Confira também os termos do LocalStack para o uso pretendido.

## Como reproduzir as avaliações externas

Os comandos desta seção dependem do repositório separado `skills-governance`, ao lado de `skills`. Quem tem apenas o catálogo pode executar a [verificação local](#verificação-local). Para rodar os testes de governança, comece na raiz do catálogo em Bash.

```bash
cd ../skills-governance
python -I -B -m unittest discover -s tests
```

A suíte básica tem 1.000 casos, com 10 positivos, 7 negativos e 3 ambíguos por skill. O gerador seleciona os casos de `eval` a partir do texto de cada pedido. O total pode mudar após uma revisão. Os casos extras de `conf` ficam fora dessa seleção. Também há 36 cenários de JVM em `evals/behavior/jvm-scenarios.md` para avaliação por rubrica.

Ainda em `skills-governance`, crie um diretório temporário novo. O gerador recria a pasta de saída e apaga seu conteúdo anterior.

```bash
workdir="$(mktemp -d)" && python -I -B evals/triggers/build_sets.py ../skills "$workdir/suite" --split eval
```

**O próximo bloco consome créditos.** Com o custo médio do piloto de US$ 0,125 por execução, 406 casos custariam cerca de US$ 51. O custo real varia. Confira os parâmetros da sua versão do Claude Code e o orçamento antes de continuar na mesma sessão.

```bash
claude plugin eval "$workdir/suite" --runs 1 --ablation none --max-cost-usd 60 --no-publish --json "$workdir/resultado.json"
python -I -B evals/triggers/analyze.py "$workdir/resultado.json" "$workdir/suite/manifest.json" "$workdir/relatorio.md"
```
