---
name: rest-api-contract
description: >-
  Independente de linguagem; referência para Java/Spring. Desenha, implementa e
  revisa APIs REST conforme o contrato: rotas versionadas, métodos e status
  corretos, representação JSON, paginação, idempotência, erros com Problem Details
  (RFC 9457), OpenAPI e evolução sem quebrar clientes. Use ao criar ou alterar
  endpoint, request, response ou tratamento de erros HTTP. Não use para alterar
  contrato aprovado sem autorização, para GraphQL ou gRPC, nem para configurar
  geração de código Java a partir do OpenAPI.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# REST API Contract

## Objetivo

Expor e manter APIs REST previsíveis: o contrato (OpenAPI, PRD ou especificação) é a fonte de verdade, o código o implementa e os testes provam cada status e corpo.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Contrato aprovado (OpenAPI, PRD, especificação) | Proponha o contrato antes de implementar e marque como proposta |
| Convenções de API do projeto (prefixo, versionamento, formato de erro, paginação) | Siga as existentes no código; sem precedente, use as referências desta Skill |
| Consumidores conhecidos | Pergunte antes de qualquer mudança incompatível |

## Fluxo de execução

1. **Recursos e rotas:** substantivos no plural, versionados (`/api/v1/orders`), sem verbos na rota.
2. **Métodos e status:** semântica da RFC 9110 em `references/http-semantics.md` (`PUT` substitui por completo, `PATCH` com formato declarado, condicionais com `ETag`); exatamente os do contrato.
3. **Representação:** DTOs próprios, nunca entidades de domínio ou linhas de banco; nomes de campos estáveis e consistentes; datas em ISO-8601 com fuso; valores monetários como decimal em string ou inteiro em centavos.
4. **Validação:** formato na borda; invariantes de negócio no domínio; tipos JSON estritos (número não aceita string e vice-versa).
5. **Erros:** Problem Details (`application/problem+json`) com `type`, `title`, `status`, `detail`, `instance` e campos de extensão estáveis (por exemplo, `code`, `errors`); centralizados; sem stack trace, SQL ou dado sensível.
6. **Coleções:** paginação com limite máximo, ordenação estável e filtros documentados.
7. **Escrita repetível:** `PUT` e `DELETE` idempotentes por natureza; `POST` que não pode duplicar efeito aceita `Idempotency-Key`.
8. **OpenAPI:** atualizado na mesma mudança (gerado do código ou fonte do código, conforme o projeto).
9. **Testes:** para cada endpoint, status de sucesso, corpo e cabeçalhos relevantes (`Location`, `Content-Type`), cada erro previsto com o corpo de erro, tipo errado de cada campo e `Accept` incompatível.

## Regras de decisão

- Mudança incompatível (remover ou renomear campo, mudar tipo, status ou semântica, tornar campo opcional obrigatório) é breaking change: nova versão da rota ou acordo com consumidores, período de convivência e aviso de descontinuação (`Deprecation`, `Sunset`).
- Adicionar campo opcional na resposta é compatível; clientes devem ignorar campos desconhecidos.
- Recurso que o usuário não pode ver: `404`, para não revelar que existe. Recurso visível com ação proibida: `403`.
- Escrita concorrente no mesmo recurso: `If-Match` com `ETag`; sem isso, o último a gravar apaga a alteração do outro.
- Dúvida que as referências não resolvem: consulte a fonte normativa listada em "Onde buscar" de cada referência; se nenhuma decide, a decisão é do contrato do projeto, registrada. Nunca apresente convenção como requisito de RFC.

## Restrições

- Não mude o contrato aprovado silenciosamente; divergência entre necessidade técnica e contrato vira pendência.
- Controller fino: sem SQL, sem acesso direto a repositório, sem regra de negócio.

## Contrato de saída

Contrato (rotas, status, corpos, erros), implementação, OpenAPI atualizado, testes por endpoint com resultado e classificação de compatibilidade da mudança.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/http-semantics.md` | Escolher método e status, `PUT` × `PATCH`, condicionais, cabeçalhos obrigatórios |
| `references/http-conventions.md` | Problem Details, JSON, paginação, compatibilidade e versionamento |
| `references/java-spring-rest.md` | Projeto Java/Spring: ProblemDetail, validação, Jackson estrito, testes |
