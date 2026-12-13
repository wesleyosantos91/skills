---
name: http-idempotency
description: >-
  Independente de linguagem; referência com SQL de PostgreSQL. Projeta,
  implementa e revisa idempotência de APIs HTTP de escrita com o header
  Idempotency-Key: escopo da chave, hash do payload, replay da resposta, 422 para
  payload divergente, 409 para requisição ainda em andamento, expiração e testes.
  Use ao criar ou revisar POST ou PATCH que não pode duplicar efeito (pagamento,
  pedido, proposta). Não use para consumidores de mensagens.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# HTTP Idempotency

## Objetivo

Permitir que o cliente repita com segurança uma requisição de escrita (timeout, duplo clique, retry automático) sem criar um segundo efeito, com decisão persistida no banco e segura entre réplicas.

Base: Internet-Draft do IETF `draft-ietf-httpapi-idempotency-key-header` (revisão -09, 21/11/2026, ainda não é RFC; https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/). Os status abaixo seguem o draft (recomendações SHOULD). Se o projeto já publicou outro contrato, mantenha-o e registre a divergência.

## Contrato HTTP

| Situação | Resposta |
| --- | --- |
| Primeira requisição com chave nova | Processa e responde normalmente (por exemplo, 201) |
| Mesma chave e mesmo conteúdo, já concluída | **Replay**: mesmo status e mesmo corpo da primeira resposta |
| Mesma chave e payload diferente | `422 Unprocessable Content` com Problem Details (RFC 9457) |
| Mesma chave ainda em processamento | Espera curta opcional; depois `409 Conflict` com Problem Details (o cliente pode repetir mais tarde) |
| Chave ausente ou inválida em operação que a exige | `400 Bad Request` com Problem Details |
| Timeout do servidor depois de aceitar a intenção | `504`; a intenção continua durável e o retry com a mesma chave é seguro |

A chave é um *String* de Structured Field (RFC 9651), ou seja, vai entre aspas: `Idempotency-Key: "8e03978e-40d5-43e8-bc93-6894a57f9324"`. O draft não fixa tamanho: publique o formato aceito (UUID recomendado, tamanho máximo definido pelo serviço) e valide sempre. Gerada pelo cliente, **uma por intenção**; retries da mesma intenção reutilizam a chave. Documente a política de expiração (o draft não define header de resposta para ela).

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Identidade do cliente (autenticação, `X-Client-Id`, tenant) | Escopo só por operação, registrado como limitação antes de multi-cliente |
| Banco do serviço | Os exemplos usam PostgreSQL; outro banco precisa de constraint única equivalente |
| Política de expiração das chaves | Proponha (por exemplo, 24 h) como pendência de negócio |

## Fluxo de execução

1. **Escopo:** chave única por `(cliente, operação, chave)`. Sem identidade de cliente, documente o risco de colisão entre clientes.
2. **Hash do payload:** SHA-256 da representação canônica dos campos relevantes (ordem de campos estável, sem campos voláteis).
3. **Reserva sem check-then-insert:** `INSERT ... ON CONFLICT DO NOTHING` (ou captura da violação de unicidade); a constraint arbitra corridas.
4. **Processamento:** efeito de negócio e conclusão do registro (status, resposta) na mesma transação, quando possível.
5. **Conflito:** leia o registro existente: hash diferente → 422; concluído → replay; em processamento → espera limitada e depois 409.
6. **Falha:** erro transitório não deve deixar a chave presa; marque `FAILED` ou remova para permitir novo processamento, conforme a semântica do erro.
7. **Registro órfão:** se a reserva for commitada antes do efeito (transações separadas) e a instância cair, a chave fica em `PROCESSING` para sempre. Prefira reserva e efeito na mesma transação: a constraint única faz a requisição concorrente esperar o commit da primeira. Se precisar de transações separadas, use lease (`locked_until`) e permita retomada após expirar.
8. **Expiração:** limpeza por job com índice em `expires_at`.
9. **Testes:** `references/postgresql-idempotency.md`, seção de testes.

## Regras de decisão

- Armazene o hash da chave (SHA-256) se a chave puder conter dado identificável; nunca registre a chave em log.
- Não deduplique pelo conteúdo de negócio (dois pedidos iguais podem ser legítimos); a chave expressa a intenção.
- Respostas de erro 4xx de validação não precisam ser persistidas; 5xx não devem virar replay permanente.
- Cache em memória não serve como fonte da decisão (restart e réplicas).
- Se a requisição publica evento, grave a intenção de publicação na mesma transação (padrão Transactional Outbox) em vez de publicar direto no broker.

## Restrições

- Não exponha detalhes internos (SQL, stack trace) nas respostas de erro.
- Não aceite a mesma chave entre operações diferentes.

## Contrato de saída

Contrato HTTP documentado (headers, status, Problem Details), esquema da tabela, fluxo de reserva e conclusão, política de expiração, limitações declaradas e testes com resultado. Em revisão: check-then-insert sem constraint, replay sem verificar hash, chave em log e `PROCESSING` sem recuperação são High ou Critical.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/postgresql-idempotency.md` | Criar a tabela, SQL de reserva e conclusão, cenários de teste |
