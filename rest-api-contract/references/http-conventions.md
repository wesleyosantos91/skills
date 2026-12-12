# Convenções HTTP

Referências oficiais: semântica HTTP, RFC 9110 (https://www.rfc-editor.org/rfc/rfc9110), Problem Details, RFC 9457 (https://www.rfc-editor.org/rfc/rfc9457), OpenAPI (https://spec.openapis.org/oas/latest.html).

## Métodos e status

| Operação | Método | Sucesso | Erros comuns |
| --- | --- | --- | --- |
| Criar | `POST /orders` | `201 Created` + `Location` | `400`, `409`, `422` |
| Ler um | `GET /orders/{id}` | `200 OK` | `404` |
| Listar | `GET /orders?page=0&size=20` | `200 OK` | `400` (paginação inválida) |
| Substituir | `PUT /orders/{id}` | `200 OK` ou `204 No Content` | `400`, `404`, `409`, `412` |
| Atualizar parcialmente | `PATCH /orders/{id}` | `200 OK` | `400`, `404`, `409` |
| Remover | `DELETE /orders/{id}` | `204 No Content` | `404` (ou `204` se idempotente por decisão) |
| Operação assíncrona | `POST` | `202 Accepted` + link de status | |

- `400`: requisição malformada ou inválida no formato. `422`: bem formada, mas viola regra de negócio (use um dos dois de forma consistente no projeto).
- `409`: conflito com o estado atual (duplicidade, versão concorrente). `412`: pré-condição (`If-Match`) falhou.
- `401`: sem autenticação válida. `403`: autenticado, sem permissão. `429`: limite de taxa, com `Retry-After`.
- `406`: `Accept` incompatível; `415`: `Content-Type` não suportado.

## Problem Details

```json
{
  "type": "https://api.example.com/problems/duplicate-code",
  "title": "Código já cadastrado",
  "status": 409,
  "detail": "Já existe um produto com o código ABC-1.",
  "instance": "/api/v1/products",
  "code": "DUPLICATE_CODE"
}
```

Erros de validação com lista de campos (`"errors": [{"field": "name", "message": "..."}]`). `type` estável e documentado; `code` estável para o cliente tratar programaticamente.

## Paginação

- Por página (`page`, `size`) com `size` máximo; ou por cursor (`cursor`, `limit`) para coleções grandes ou que mudam muito.
- Ordenação estável (inclua um desempate único, como o `id`).
- Resposta com os metadados (`page`, `size`, `totalElements` ou `nextCursor`).

## Concorrência otimista

`ETag` na leitura e `If-Match` na escrita; versão divergente retorna `412` (ou `409`, conforme o contrato).

## Versionamento

Versão no caminho (`/api/v1`) é a forma mais visível; mude a versão maior só em breaking change. Descontinuação com os cabeçalhos `Deprecation` (RFC 9745) e `Sunset` (RFC 8594) e prazo comunicado.
