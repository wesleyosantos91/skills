# Carga, capacidade e objetivos de serviço

Use este guia para estimativas e para revisar premissas de escala. As fórmulas abaixo são contas de planejamento com as condições indicadas. Os exemplos usam dados fictícios. Fontes oficiais consultadas em 14/12/2026.

## Defina a unidade antes da conta

Diferencie usuários ativos, operações de negócio, requisições HTTP, tentativas, mensagens e gravações. Registre a janela, a distribuição por operação, a concentração por cliente ou chave e a procedência de cada entrada. Se só houver usuários por dia, falta o número de operações por usuário para estimar tráfego.

A [Microsoft orienta medir a carga, os recursos e os gargalos](https://learn.microsoft.com/en-us/azure/well-architected/performance-efficiency/capacity-planning). O [Google SRE explica por que contar requisições pode esconder saturação](https://sre.google/sre-book/handling-overload/). Separe operações caras e baratas. Compare CPU, memória, conexões, I/O e latência para a mesma mistura de tráfego.

| Pergunta | Conta inicial | Quando revisar |
| --- | --- | --- |
| Quanto tráfego entra? | Operações observadas divididas pelos segundos da janela | Use uma janela de pico separada. Sem série temporal, trate o fator de pico como hipótese. |
| Quanto chega à dependência? | Some, por operação, a taxa de entrada multiplicada pelo número médio de chamadas à dependência | Inclua chamadas em paralelo, tentativas adicionais, leituras atendidas pelo cache e tarefas em segundo plano. |
| Quantas operações ficam em andamento? | Em regime estável, taxa média concluída por segundo × duração média em segundos | Use a mesma população e a mesma fronteira de medição. Veja o [exemplo de concorrência da AWS](https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.html). O produto com p99 não estima a concorrência média. |
| Qual o volume retido? | Novos registros por dia × bytes médios por registro × dias retidos | Separe atualizações, índices, réplicas, backups e compressão. Informe se usa GB ou GiB. |
| A fila volta ao normal? | Durante a sobrecarga, acréscimo = (entradas/s − conclusões/s) × duração. Depois, tempo de drenagem = pendências ÷ (conclusões/s − novas entradas/s) | Suponha taxas constantes em cada trecho e inclua o estoque inicial. Sem capacidade excedente, não há previsão finita de drenagem. Veja [nivelamento por fila](https://learn.microsoft.com/en-us/azure/architecture/patterns/queue-based-load-leveling). |

**Exemplo de leitura e escrita.** Um catálogo recebe 864.000 requisições em 24 horas, média de 10/s. Em uma janela estável de pico, conclui 60/s com duração média de 200 ms. Isso equivale a 12 operações simultâneas em média nessa janela. Se 20% das requisições diárias criarem um registro de 2 KiB, 30 dias exigem `864.000 × 0,20 × 2.048 × 30 = 10.616.832.000 bytes` de dados brutos, cerca de 9,89 GiB.

**Exemplo de fila.** Uma fila vazia recebe 80 tarefas/s por 120 s. Os consumidores concluem 50/s. Restam 3.600 tarefas. Quando a entrada cai para 20/s, sobram 30 conclusões/s para drenar a fila em 120 s. Se a entrada ficar em 50/s, a fila permanece atrasada. O tempo para zerar a fila não é a latência de cada tarefa. Meça também a idade da tarefa mais antiga e o tempo até a conclusão.

## Defina o que o usuário percebe

Segundo o [Google SRE](https://sre.google/sre-book/service-level-objectives/), o indicador de nível de serviço (SLI) mede uma propriedade do serviço. O objetivo de nível de serviço (SLO) define a meta. Especifique ponto de medição, população elegível, condição de sucesso, limiar, janela e tratamento de eventos sem telemetria.

Para um [SLO baseado em eventos](https://sre.google/workbook/implementing-slos/), use `SLI = eventos bons / eventos elegíveis`. Sem eventos elegíveis, informe ausência de amostra. Um objetivo de 99,9% em 2.000.000 de operações elegíveis admite 2.000 operações ruins na janela. Não converta esse orçamento diretamente em minutos de indisponibilidade.

Em um exemplo de tarefa assíncrona, o sucesso exige que o cliente consiga consultar o resultado correto até 60 s após o aceite. Conte como falhas também as tarefas aceitas que ultrapassaram o prazo sem concluir. Meça o tempo de aceite separadamente. A resposta HTTP [202 Accepted](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.3) registra aceite para processamento.

## Transforme a estimativa em um teste

- Escolha a variável que mais altera a decisão, como concentração em uma chave ou duração da chamada mais lenta. Varie essa entrada com as demais constantes e recalcule.
- Para estimar réplicas, use capacidade sustentável por réplica medida com a mesma mistura de tráfego e os limites de latência e erros. Verifique dependências compartilhadas e perda de capacidade durante falhas antes de extrapolar linearmente.
- Registre taxa oferecida, taxa concluída, erros, latência por percentil e saturação. Compare o caminho completo com a meta. Não some percentis de componentes para afirmar um percentil do fluxo.
- Sem medições, entregue a fórmula, a incerteza dominante e o próximo experimento. Para custo, separe parcela fixa, consumo, armazenamento e transferência com preços oficiais da região e da data relevantes.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Demanda, estimativas e limites de capacidade | [Azure Well-Architected, Capacity planning](https://learn.microsoft.com/en-us/azure/well-architected/performance-efficiency/capacity-planning) |
| Escolha de indicadores e janela do orçamento | [Google SRE Workbook, Implementing SLOs](https://sre.google/workbook/implementing-slos/) |
| Comportamento sob sobrecarga | [Google SRE, Handling Overload](https://sre.google/sre-book/handling-overload/) |
