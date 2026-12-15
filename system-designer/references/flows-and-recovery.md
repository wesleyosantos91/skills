# Fluxos, dados e recuperação

Use este guia para transformar os requisitos em um desenho verificável. As perguntas e os exemplos são sugestões de análise. Fontes consultadas em 14/12/2026.

## Faça o caminho de uma operação

1. **Contexto.** Identifique quem inicia a ação, os sistemas externos, as fronteiras de confiança e o que o usuário considera concluído. Se usar C4, escolha a [vista que responde à pergunta](https://c4model.com/diagrams). No [diagrama de contêineres](https://c4model.com/diagrams/container), mostre aplicações e armazenamentos de dados, com responsabilidades e protocolos.
2. **Entrada.** Identifique o contrato, a identidade do solicitante, a autorização sobre o recurso e o comportamento diante de repetições. Siga os dados sensíveis ao atravessar fronteiras. Registre ameaças, controles e como verificar cada controle, conforme o [guia de desenho seguro da Microsoft](https://learn.microsoft.com/en-us/azure/well-architected/security/secure-development-lifecycle).
3. **Escrita.** Nomeie o dono do estado, a regra de negócio protegida, o limite da transação e o momento da confirmação durável. Mostre o resultado de duas solicitações concorrentes e de uma resposta perdida.
4. **Leitura.** Descreva o que uma consulta pode retornar imediatamente após a escrita. Identifique a fonte de verdade, cópias derivadas, defasagem tolerável e o caminho para reconstruí-las.
5. **Saída.** Inclua resposta, evento ou consulta de progresso, prazo de conclusão e correlação entre etapas. O diagrama e a sequência textual devem concordar sobre quem chama quem, quem grava e onde uma falha fica visível.

## Justifique cada componente adicional

Use os [estilos de arquitetura da Microsoft](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/) como alternativas e os [critérios do Google Cloud Well-Architected](https://docs.cloud.google.com/architecture/framework) para comparar operação, segurança, confiabilidade, desempenho e custo. Compare com a mesma demanda e as mesmas restrições.

| Pressão observada | Verificação antes de decidir | Risco que acompanha a escolha |
| --- | --- | --- |
| Consultas e gravações exigem modelos diferentes | Mapeie chaves, transações, índices e consultas pela [forma de acesso](https://learn.microsoft.com/en-us/azure/architecture/data-guide/technology-choices/understand-data-store-models). Verifique se a solução atual pode atender com ajustes locais. | Uma segunda cópia exige atualização, controle de atraso e reconstrução. |
| Leituras repetidas sobrecarregam a origem | Para [Cache-Aside](https://learn.microsoft.com/en-us/azure/architecture/patterns/cache-aside), defina chave, escopo de acesso, validade, invalidação e comportamento com cache vazio. | Dados desatualizados, pico de faltas simultâneas e vazamento entre clientes se a chave não separar o escopo. |
| Um limite de escrita ou armazenamento foi medido | Para [particionamento horizontal](https://learn.microsoft.com/en-us/azure/architecture/patterns/sharding), teste distribuição da chave, consultas entre partições e redistribuição de dados. | Uma chave quente pode continuar limitando a capacidade. Operações que atravessam partições ficam mais complexas. |
| Uma tarefa longa bloqueia o cliente | Se o cliente aceita aguardar, compare a execução direta com [processamento assíncrono e consulta de estado](https://learn.microsoft.com/en-us/azure/architecture/patterns/asynchronous-request-reply). | É preciso controlar aceite durável, duplicação, expiração, falha terminal e idade da fila. |

## Analise falhas e reversão

Aplique a [análise de modos de falha](https://learn.microsoft.com/en-us/azure/well-architected/reliability/failure-mode-analysis) ao caminho crítico. Para cada dependência, registre o efeito de indisponibilidade, lentidão ou resultado incerto. Identifique o estado durável, a resposta ao usuário, o sinal de detecção e o mecanismo de recuperação.

**Exemplo hipotético de reserva da última vaga.** A regra exige no máximo uma confirmação. Compare uma gravação condicional no dono da vaga com uma fila de solicitações. A fila pode amortecer picos, mas o consumidor ainda precisa proteger a regra. Se o cliente exige confirmação imediata, valide se o processamento assíncrono satisfaz esse contrato.

| Situação | Comportamento a demonstrar | Evidência esperada |
| --- | --- | --- |
| Duas pessoas tentam reservar a última vaga | Só uma consegue confirmar. A outra recebe o resultado previsto pelo contrato. | Teste concorrente e contagem de confirmações persistidas. |
| A resposta se perde depois da gravação | A mesma intenção pode recuperar o resultado anterior, sem nova reserva. | Teste de repetição com a mesma identidade de operação, conforme a [orientação de idempotência da AWS](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_prevent_interaction_failure_idempotent.html). |
| Uma cópia de leitura está atrasada | A decisão de confirmar usa o estado autorizado. A resposta deixa claro se a consulta ainda está pendente. | Teste com atraso controlado e medida do tempo de convergência. |

Para recuperação de desastre, derive do impacto de negócio o **RTO**, tempo alvo para restaurar o serviço, e o **RPO**, perda de dados tolerada expressa em tempo. Registre o início da contagem e o critério de recuperação. Compare [objetivos](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_planning_for_recovery_objective_defined_recovery.html) com [resultados de restaurações testadas](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_planning_for_recovery_dr_tested.html).

Na [implantação gradual](https://learn.microsoft.com/en-us/azure/well-architected/operational-excellence/safe-deployments), defina população inicial, sinais de saúde e critérios para avançar ou parar. Se a versão anterior não consegue ler os novos dados, registre a correção para frente ou a reconciliação necessária. Reverter o executável não desfaz gravações já confirmadas.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte técnica |
| --- | --- |
| Quando o ganho de implantar serviços separadamente compensa o custo de distribuí-los? | [microservices.io, Microservice Architecture](https://microservices.io/patterns/microservices.html) |
| Nível de detalhe e público do desenho | [Modelo C4, diagramas](https://c4model.com/diagrams) |
| Avaliação de alternativas e riscos | [Google Cloud Well-Architected Framework](https://docs.cloud.google.com/architecture/framework) |
| Dependências críticas e mitigação | [Azure Well-Architected, Failure mode analysis](https://learn.microsoft.com/en-us/azure/well-architected/reliability/failure-mode-analysis) |
| Recuperação após interrupção ou perda de dados | [AWS Well-Architected, REL13-BP01](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_planning_for_recovery_objective_defined_recovery.html) |
