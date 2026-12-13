# Plano de testes de falha

Rode com banco e broker reais (Testcontainers ou ambiente isolado), com pelo menos duas instâncias do relay. Testes com mocks não provam as invariantes.

| # | Cenário | Resultado esperado |
| --- | --- | --- |
| 1 | Rollback da transação de negócio | Nenhuma linha na Outbox |
| 2 | Broker indisponível | Pendência permanece, `attempts` cresce, `next_attempt_at` com jitter persistido; publica quando o broker volta |
| 3 | Falha ao confirmar depois do ACK | Lease expira, outro relay republica o mesmo `eventId`; a Inbox mantém um efeito |
| 4 | Duas instâncias do relay em paralelo | Cada pendência reivindicada por uma só; nenhuma perdida |
| 5 | Encerramento abrupto do relay durante a publicação | Retomada após o lease, sem limpeza manual |
| 6 | Dono antigo volta após o lease | A confirmação dele atualiza zero linhas (fencing) |
| 7 | Nenhuma conexão nem lock retido durante a espera do broker | Verificado em `pg_stat_activity` ou `pg_locks` durante a publicação |
| 8 | Mesma mensagem entregue três vezes ao consumidor | Um efeito; offsets ou ACKs confirmados |
| 9 | Falha SQL depois de reservar a Inbox | Rollback da Inbox e do efeito; mensagem reentregue e aplicada após correção |
| 10 | Mesmo `eventId` com conteúdo diferente | Erro observável, sem efeito |
| 11 | Dois eventos do mesmo agregado com duas réplicas do relay (se a ordem for exigida) | Publicados na ordem de `occurred_at` |
| 12 | Pendência atinge o limite de tentativas | Linha mantida, marcada como falha terminal, alerta disparado |

Injete falhas só no ambiente isolado de teste (por exemplo, constraint temporária no banco do teste), nunca por endpoint de produção.

Registre o resultado de cada cenário: comando, estado (PASS, FAIL, NOT RUN) e saída resumida.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Testes com Kafka e PostgreSQL reais | https://testcontainers.com/ |
| Inspeção de locks e conexões | https://www.postgresql.org/docs/current/view-pg-locks.html e https://www.postgresql.org/docs/current/monitoring-stats.html |
