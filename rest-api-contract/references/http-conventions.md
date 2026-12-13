# Representação, erros, paginação e evolução

Complementa `http-semantics.md` (métodos, status e cabeçalhos). Fontes normativas citadas em cada seção.

## Mapa de rotas (convenção)

| Operação | Rota | Sucesso | Erros comuns |
| --- | --- | --- | --- |
| Criar | `POST /api/v1/orders` | `201` + `Location` | `400`, `409`, `422` |
| Ler um | `GET /api/v1/orders/{id}` | `200` (ou `304`) | `404` |
| Listar | `GET /api/v1/orders?status=OPEN&limit=20` | `200` | `400` |
| Substituir | `PUT /api/v1/orders/{id}` | `200`/`204` (`201` se criou) | `400`, `404`, `409`, `412`, `428` |
| Atualizar parte | `PATCH /api/v1/orders/{id}` | `200`/`204` | `400`, `409`, `412`, `415`, `422` |
| Remover | `DELETE /api/v1/orders/{id}` | `204` | `404` |
| Ação de domínio | `POST /api/v1/orders/{id}/cancel` | `200`/`204` (`202` se assíncrona) | `409` (estado não permite) |

Substantivos no plural, sem verbo na rota, exceto ações de domínio que não cabem em CRUD (como sub-recurso de ação). Identificadores opacos e estáveis.

## Problem Details (RFC 9457)

Fonte: https://www.rfc-editor.org/rfc/rfc9457 (substitui a RFC 7807). Media type `application/problem+json`.

| Membro | Regra |
| --- | --- |
| `type` | URI que identifica o **tipo** de problema; é o que o cliente usa para tratar o erro. Sem tipo específico, `about:blank` (e então `title` é a frase do status). Prefira URI resolvível com documentação |
| `title` | Resumo curto do tipo, igual para todas as ocorrências |
| `status` | Igual ao status HTTP da resposta (é só informativo) |
| `detail` | Explicação desta ocorrência, para humanos; o cliente não deve fazer parse dela |
| `instance` | URI desta ocorrência (por exemplo, ID de correlação resolvível) |
| Extensões | Membros adicionais estáveis (`code`, `errors`); o cliente ignora os que não conhece |

```json
{
  "type": "https://api.example.com/problems/validation-error",
  "title": "Requisição inválida",
  "status": 400,
  "detail": "2 campos inválidos.",
  "instance": "/api/v1/orders",
  "errors": [
    { "pointer": "#/items/0/quantity", "detail": "deve ser maior que zero" },
    { "pointer": "#/customerId", "detail": "é obrigatório" }
  ]
}
```

- Vários erros do mesmo tipo vão numa extensão (`errors`) com JSON Pointer (RFC 6901) para o campo, como no exemplo da própria RFC 9457 (seção 3).
- Nunca inclua stack trace, SQL, nome de classe ou dado sensível; registre-os no log com o ID de correlação.
- Tipos reutilizáveis entre APIs podem vir do registro da IANA (HTTP Problem Types).

## JSON

Fontes: RFC 8259 (JSON), RFC 7493 (I-JSON), RFC 3339 (datas).

- Sem nomes de membro duplicados (I-JSON, 2.3).
- Números além da precisão de IEEE 754 double (inteiros acima de 2^53, como IDs de 64 bits) vão como **string** (I-JSON, 2.2).
- Valores monetários: decimal em string (`"10.50"`) ou inteiro na menor unidade (`1050`), com a moeda explícita; nunca `float`.
- Datas e horas: RFC 3339 com fuso (`2026-12-12T14:30:00Z`); só data: `2026-12-12`.
- Enums como string estável; documente que valores novos podem surgir e que o cliente deve tolerá-los.
- Campo ausente versus `null`: defina e documente a diferença (importa em `PATCH`).
- Tipos estritos: `"123"` não é número e `123` não é string; rejeite com `400`.

## Coleções e paginação

- Limite padrão e máximo documentados (por exemplo, `limit` padrão 20, máximo 100); acima do máximo, `400` ou ajuste ao máximo. Documente qual.
- **Cursor** (`cursor` opaco + `limit`) para coleções grandes ou que mudam: estável sob inserção. **Offset** (`page`, `size`) só para coleções pequenas e estáveis: degrada com volume e pula ou repete itens quando há inserção.
- Ordenação estável com desempate único (`ORDER BY created_at, id`).
- Navegação no corpo (`nextCursor`) ou no cabeçalho `Link` (RFC 8288) com `rel="next"`.
- `totalElements` só se for barato; contar tabela grande a cada página é caro.
- Filtros com nomes de campo e operadores documentados; rejeite filtro desconhecido com `400`.

## Concorrência otimista

`ETag` na leitura e `If-Match` na escrita (`PUT`, `PATCH`, `DELETE`). Divergência: `412`. Condição ausente quando obrigatória: `428`. Detalhes em `http-semantics.md`.

## Compatibilidade e versionamento

| Mudança | Compatível? |
| --- | --- |
| Adicionar campo opcional na resposta | Sim (cliente deve ignorar desconhecidos) |
| Adicionar campo opcional na requisição | Sim |
| Adicionar valor de enum na resposta | Só se o cliente foi orientado a tolerar; senão, trate como breaking |
| Remover ou renomear campo; mudar tipo, formato ou semântica | **Não** |
| Tornar obrigatório um campo opcional da requisição | **Não** |
| Mudar status de sucesso ou de erro, ou o `type` de um problema | **Não** |
| Novo endpoint | Sim |

- Breaking change: nova versão maior (`/api/v2`) ou acordo com todos os consumidores, período de convivência e aviso.
- Descontinuação: `Deprecation` (RFC 9745) com a data da descontinuação e `Sunset` (RFC 8594) com a data de desligamento, mais `Link` com `rel="deprecation"` apontando a documentação.
- O OpenAPI versionado no repositório é o contrato; mudanças nele passam por revisão como código.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Problem Details | RFC 9457: https://www.rfc-editor.org/rfc/rfc9457; tipos registrados: https://www.iana.org/assignments/http-problem-types |
| JSON e interoperabilidade | RFC 8259 e RFC 7493: https://www.rfc-editor.org/rfc/rfc7493 |
| Datas | RFC 3339: https://www.rfc-editor.org/rfc/rfc3339 |
| JSON Pointer | RFC 6901: https://www.rfc-editor.org/rfc/rfc6901 |
| Links e paginação | RFC 8288: https://www.rfc-editor.org/rfc/rfc8288 |
| Descontinuação | RFC 9745: https://www.rfc-editor.org/rfc/rfc9745 e RFC 8594: https://www.rfc-editor.org/rfc/rfc8594 |
| Descrição da API | OpenAPI Specification (versão em uso no projeto): https://spec.openapis.org/oas/ |
| URI e caracteres permitidos | RFC 3986: https://www.rfc-editor.org/rfc/rfc3986 |
