---
name: contract-testing
description: >-
  Independente de linguagem; referência para Java/Spring (Spring Cloud Contract,
  WireMock e approval de JSON). Prova contratos de API e de eventos em teste:
  contratos de provider, contratos dirigidos pelo consumidor (Pact), stubs
  gerados para consumidores, validação por JSON Schema ou OpenAPI e approval
  testing de respostas. Use ao expor ou consumir API entre times, ao mudar
  resposta ou evento publicado, quando o contrato só existe em documento ou
  para escrever contrato de mensagem de um evento (Spring Cloud Contract
  messaging, Pact de mensagens). Não use para desenhar a API nem o fluxo de
  mensageria.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Contract Testing

## Objetivo

Detectar em teste, antes do deploy, qualquer quebra entre o que o provider entrega e o que os consumidores esperam, sem depender de ambiente integrado.

## Escolha da técnica

| Situação | Técnica |
| --- | --- |
| Provider define o contrato e publica stubs para consumidores | Contrato de provider (Spring Cloud Contract) com stubs WireMock |
| Vários consumidores com necessidades diferentes, times independentes | Consumer-driven (Pact) com broker de contratos e `can-i-deploy` |
| Contrato fonte é um OpenAPI (API-first) | Validação de requisições e respostas contra o OpenAPI nos testes do provider |
| Resposta grande ou estável, risco de mudança acidental | Approval testing (snapshot) do JSON, com campos voláteis normalizados |
| Eventos assíncronos | Contrato de mensagem (Spring Cloud Contract messaging, Pact message) ou checagem de compatibilidade de schema no registry (Avro, Protobuf, JSON Schema) |

Mudança de técnica ou adoção de broker de contratos é decisão arquitetural: registre em ADR com alternativas.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Especificação da API (OpenAPI, contratos existentes) | Derive do código e marque como contrato inferido, a confirmar |
| Lista de consumidores e o que usam | Pergunte; sem ela, cubra o contrato público inteiro |
| Ferramenta já usada no projeto | Descubra pelo build; não introduza outra sem decisão |

## Fluxo de execução

1. Liste as interações: método, caminho, cabeçalhos relevantes, corpos e **todos** os status documentados (sucesso, validação, não encontrado, conflito).
2. Escreva um contrato por interação, com matchers para valores variáveis (IDs, datas) em vez de valores fixos.
3. Gere os testes do provider (ou rode a verificação Pact) com uma classe base que isola dependências externas, sem mockar a camada web.
4. Publique stubs ou contratos versionados com o artefato.
5. No consumidor, teste contra os stubs gerados, não contra mocks escritos à mão.
6. Em approval testing, normalize campos voláteis e revise o diff do arquivo aprovado no PR.
7. Na CI, quebra de contrato reprova o build; registre comando, resultado (PASS, FAIL, SKIP, NOT RUN) e saída resumida.

## Regras de decisão

- Contrato descreve o comportamento observável, não detalhes de implementação.
- Mudança incompatível (remover campo, mudar tipo, mudar status) exige versão nova da API ou acordo com os consumidores; o teste de contrato não é o lugar de "atualizar o esperado" para passar.
- Matchers amplos demais (`.+` em tudo) não provam nada; restrinja formato onde ele importa.
- Teste de contrato não substitui teste de integração com banco nem teste de regra de negócio.
- Com Pact, o contrato só protege o deploy se o provider verifica os pacts de produção e da branch principal (consumer version selectors) e a CI roda `can-i-deploy` e `record-deployment`.

## Restrições

- Não atualize arquivos aprovados ou contratos só para o teste passar sem revisar o impacto nos consumidores.
- Não use dados pessoais reais nos contratos; use dados sintéticos.

## Contrato de saída

Técnica escolhida e motivo, lista de interações cobertas (com status), arquivos de contrato, configuração do build, resultado dos testes do provider e do consumidor, e as quebras encontradas com severidade (quebra para consumidor existente é Critical).

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/java-spring-contracts.md` | Projeto Java/Spring: Spring Cloud Contract, WireMock, approval de JSON, validação por schema e práticas do Pact (provider states, selectors, `can-i-deploy`) |
