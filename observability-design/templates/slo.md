# SLI, SLO e error budget — <jornada>

Campos sem resposta ficam como "não informado". Meta de SLO só com acordo do negócio.

## Jornada e população

<Operação crítica, usuários afetados, fonte dos eventos, exclusões (tráfego interno, testes sintéticos).>

## SLI

| Campo | Valor |
| --- | --- |
| Evento bom | <ex.: requisição concluída com status < 500 em menos de 300 ms> |
| Evento total | <ex.: requisições válidas na rota X> |
| Fonte e consulta | <métrica e consulta exata> |
| Ponto de medição | <load balancer, aplicação, cliente> |

## SLO

| Janela | Meta | Status | Racional |
| --- | --- | --- | --- |
| <28 dias> | <99,5%> | Proposto / Acordado com <quem> em <data> | <valor para o usuário × custo> |

## Error budget e alertas

| Alerta | Burn rate | Janela longa | Janela curta | Ação |
| --- | --- | --- | --- | --- |
| Página | <14,4×> | <1 h> | <5 min> | <runbook> |
| Página | <6×> | <6 h> | <30 min> | <runbook> |
| Ticket | <1×> | <3 dias> | <6 h> | |

## Política

<Responsável; o que acontece quando o budget acaba (congelar mudanças, priorizar confiabilidade); exceções e validade.>

## Teste

<Como o alerta foi disparado em teste (dados sintéticos) e a recuperação observada; data real ou "não executado".>
