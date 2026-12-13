# Semântica HTTP: métodos, status e cabeçalhos

Fonte normativa: RFC 9110, *HTTP Semantics* (https://www.rfc-editor.org/rfc/rfc9110). Os números entre parênteses são seções da RFC 9110, salvo indicação. "MUST" e "SHOULD" são os requisitos da RFC; o resto é convenção recomendada.

## Propriedades dos métodos (9.2)

| Método | Seguro | Idempotente | Cacheável | Corpo na requisição |
| --- | --- | --- | --- | --- |
| `GET` | Sim | Sim | Sim | Sem semântica definida: não use (9.3.1) |
| `HEAD` | Sim | Sim | Sim | Não |
| `POST` | Não | **Não** | Só com frescor explícito (raro) | Sim |
| `PUT` | Não | Sim | Não | Sim: representação **completa** |
| `PATCH` (RFC 5789) | Não | Não (pode ser, conforme o formato) | Não | Sim: documento de patch |
| `DELETE` | Não | Sim | Não | Sem semântica definida: não use |
| `OPTIONS` | Sim | Sim | Não | Raro |

Idempotente significa que **o efeito pretendido no servidor** é o mesmo com uma ou N requisições, e não que a resposta seja igual. Um segundo `DELETE` pode responder `404`, e o método continua idempotente.

## GET (9.3.1)

- `200` com a representação, ou `404` se o recurso não existe (ou se o usuário não pode saber que ele existe).
- Leitura condicional: envie `ETag` (8.8.3) ou `Last-Modified`. Se o cliente mandar `If-None-Match` e a representação não tiver mudado, responda `304 Not Modified` sem corpo (15.4.5).
- Filtros, ordenação e paginação vão na query. Dados sensíveis (token, CPF, e-mail) nunca vão na URL, porque ela aparece em logs, histórico e `Referer` (17.9).

## POST (9.3.3)

| Situação | Resposta |
| --- | --- |
| Criou recurso | `201 Created` + `Location` com a URI do novo recurso (15.3.2, 10.2.2); corpo com a representação é opcional, mas convencional |
| Ação sem recurso novo (por exemplo, `POST /orders/{id}/cancel`) | `200` com resultado ou `204` sem corpo |
| Processamento assíncrono | `202 Accepted` com o estado e um monitor de status (15.3.3), por exemplo `Location: /operations/{id}`; o monitor responde `200` com o progresso e, ao concluir, aponta o resultado (`303 See Other` ou link) |
| Resultado equivalente a recurso existente | Pode responder `303 See Other` para ele (9.3.3) |
| Repetição não pode duplicar efeito | `Idempotency-Key` (draft do IETF em "Onde buscar"): mesma chave e mesmo payload repetem a resposta; payload diferente, `422`; chave em andamento, `409` |

`POST` não é idempotente: retry automático de cliente ou de gateway pode duplicar o efeito.

## PUT (9.3.4)

`PUT` **substitui** o estado do recurso alvo pela representação enviada. Use quando o cliente conhece a URI do recurso.

| Situação | Resposta (RFC 9110) |
| --- | --- |
| Recurso não existia e foi criado | **MUST** `201 Created` |
| Recurso existia e foi substituído | **MUST** `200 OK` (com representação) ou `204 No Content` |
| Representação inconsistente com o recurso (tipo, restrições) | `409 Conflict` ou `415 Unsupported Media Type`, com explicação |
| Recurso não existe e o servidor não permite criação por `PUT` | `404` (documente; a criação fica no `POST` da coleção) |

Regras:

1. **Representação completa.** Campo ausente no corpo significa "sem valor" (ou o default documentado), não "mantenha o atual". Para atualização parcial, use `PATCH`. A própria RFC indica `PATCH` ou um sub-recurso próprio para atualização parcial (9.3.4).
2. **Campos que o servidor controla** (`id`, `createdAt`, `version`): ignore-os ou rejeite divergência com `400`/`409`. Documente qual dos dois.
3. **`id` no corpo diferente do `id` da URI:** `400` ou `409`, nunca sobrescreva outro recurso.
4. **Atualização perdida (lost update):** exija `If-Match: "<etag>"` (13.1.1). Se a ETag não confere, `412 Precondition Failed` (15.5.13). Se a requisição não traz a condição e ela é obrigatória, `428 Precondition Required` (RFC 6585, seção 3).
5. **Criar sem sobrescrever:** `If-None-Match: *` faz o `PUT` falhar com `412` se o recurso já existir (13.1.2).
6. **ETag na resposta:** só devolva validador (`ETag`) se a representação foi gravada sem transformação; caso contrário, o cliente precisa fazer `GET` (9.3.4).
7. **Idempotência real:** repetir o mesmo `PUT` deixa o mesmo estado. Efeitos colaterais (evento, e-mail) só disparam se o estado mudou de fato.

## PATCH (RFC 5789)

`PATCH` aplica um **documento de alterações** e é atômico: ou aplica tudo, ou nada (RFC 5789, seção 2).

| Formato | Media type | Semântica |
| --- | --- | --- |
| JSON Merge Patch (RFC 7396) | `application/merge-patch+json` | Objeto parcial; campo com `null` **remove** o campo; arrays são substituídos inteiros |
| JSON Patch (RFC 6902) | `application/json-patch+json` | Lista de operações (`add`, `remove`, `replace`, `move`, `copy`, `test`) com JSON Pointer (RFC 6901) |

| Situação | Resposta (RFC 5789, seção 2.2) |
| --- | --- |
| Sucesso | `200` com a representação ou `204` |
| Formato de patch não suportado | `415`, com `Accept-Patch` listando os formatos aceitos (seção 3.1) |
| Documento de patch malformado | `400` |
| Patch válido, mas resultado inválido para o recurso | `422` |
| Conflito com o estado atual | `409` |
| Condição falhou (`If-Match`) | `412` |

- Anuncie os formatos com `Accept-Patch` na resposta de `OPTIONS` (ou de `GET`).
- Com Merge Patch, `null` não serve para "definir o valor como nulo" quando o campo aceita nulo. Se isso for necessário, use JSON Patch.
- Use `If-Match` como no `PUT`; a operação `test` do JSON Patch também serve de pré-condição.
- Não aceite `PATCH` com `application/json` genérico sem definir a semântica: o contrato precisa dizer qual formato vale.

## DELETE (9.3.5)

- Sucesso: `204` sem corpo, `200` com representação do estado final, ou `202` se a remoção for assíncrona.
- Repetição: `404` (recurso não existe mais) ou `204` (idempotência também na resposta). Escolha um, documente e mantenha em toda a API.
- `410 Gone` (15.5.11) só se o servidor souber que a remoção é permanente e quiser informar isso.
- Exclusão lógica (soft delete) é detalhe interno: o `GET` seguinte responde `404` ou `410`.

## HEAD e OPTIONS

- `HEAD` (9.3.2): mesmos cabeçalhos do `GET`, sem corpo. Frameworks costumam implementar automaticamente; não o quebre.
- `OPTIONS` (9.3.7): `Allow` com os métodos suportados. Preflight de CORS também usa `OPTIONS`, com cabeçalhos próprios (especificação Fetch do WHATWG).

## Status com requisito normativo

| Status | Requisito |
| --- | --- |
| `201` | `Location` com a URI do recurso criado (15.3.2) |
| `204` | Sem corpo (15.3.5) |
| `304` | Sem corpo; envie os cabeçalhos que iriam num `200` (`ETag`, `Cache-Control`, `Vary`) (15.4.5) |
| `401` | **MUST** enviar `WWW-Authenticate` (15.5.2, 11.6.1) |
| `403` | Autenticado sem permissão; para não revelar existência, use `404` (15.5.4) |
| `405` | **MUST** enviar `Allow` com os métodos suportados (15.5.6) |
| `406` | Nenhuma representação atende ao `Accept` (15.5.7) |
| `409` | Conflito com o estado atual; o corpo explica como resolver (15.5.10) |
| `412` | Pré-condição (`If-Match`, `If-Unmodified-Since`) falhou (15.5.13) |
| `413` | Corpo grande demais; pode enviar `Retry-After` se for temporário (15.5.14) |
| `415` | Media type ou codificação não suportados; informe os aceitos (`Accept`, `Accept-Encoding`, `Accept-Patch`) (15.5.16) |
| `422` | Sintaxe correta, conteúdo semanticamente inválido (15.5.21) |
| `428` | Requisição sem a condição exigida (RFC 6585, seção 3) |
| `429` | Limite de taxa; `Retry-After` recomendado (RFC 6585, seção 4) |
| `500` | Falha inesperada; sem detalhe interno no corpo (15.6.1) |
| `503` | Indisponível temporariamente; `Retry-After` quando souber (15.6.4) |

`400` versus `422`: `400` para requisição malformada (JSON inválido, tipo errado, parâmetro ausente); `422` para conteúdo bem formado que viola regra. Use a divisão de forma consistente na API inteira.

## Cabeçalhos

| Cabeçalho | Uso |
| --- | --- |
| `Location` (10.2.2) | URI do recurso criado (`201`) ou do monitor (`202`) |
| `ETag` (8.8.3) | Validador forte (`"abc"`) para `If-Match`; fraco (`W/"abc"`) só para cache |
| `Cache-Control` (RFC 9111) | `no-store` para dados sensíveis; `private` para dados por usuário; `max-age` para o que pode ficar em cache |
| `Vary` (12.5.5) | Cabeçalhos de requisição que mudam a resposta (por exemplo, `Accept`, `Accept-Language`) |
| `Retry-After` (10.2.3) | Com `429`, `503` e, quando útil, `413` |
| `Allow` (10.2.1) | Com `405` e em `OPTIONS` |
| `Link` (RFC 8288) | Paginação (`rel="next"`, `"prev"`) e documentação (`rel="describedby"`) |
| `Deprecation` (RFC 9745) e `Sunset` (RFC 8594) | Descontinuação de rota ou versão |

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Semântica de método, status, cabeçalho, negociação de conteúdo, condicionais | RFC 9110: https://www.rfc-editor.org/rfc/rfc9110 |
| Cache | RFC 9111: https://www.rfc-editor.org/rfc/rfc9111 |
| `PATCH` e formatos | RFC 5789, RFC 7396, RFC 6902: https://www.rfc-editor.org/rfc/rfc5789 |
| `428`, `429` | RFC 6585: https://www.rfc-editor.org/rfc/rfc6585 |
| Lista oficial de status, cabeçalhos e métodos | IANA HTTP registries: https://www.iana.org/assignments/http-status-codes e https://www.iana.org/assignments/http-fields |
| Relações de link (`next`, `describedby`) | IANA Link Relations: https://www.iana.org/assignments/link-relations |
| Idempotency-Key (draft, ainda não RFC) | https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/ |
| Cabeçalhos de rate limit (draft) | https://datatracker.ietf.org/doc/draft-ietf-httpapi-ratelimit-headers/ |
| CORS | Fetch Standard: https://fetch.spec.whatwg.org/ |

Se nenhuma fonte normativa decide a questão, a decisão é do contrato do projeto: registre-a (OpenAPI ou ADR) e aplique igual em toda a API. Não invente requisito normativo.
