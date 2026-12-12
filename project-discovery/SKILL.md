---
name: project-discovery
description: >-
  Independente de stack; checklist específico para Java/Spring em referência.
  Mapeia o projeto existente antes de uma mudança relevante: linguagem e versões
  efetivas, módulos, arquitetura real, persistência, mensageria, APIs,
  configuração, testes, convenções, ADRs e restrições, separando fatos,
  inferências, incógnitas e restrições. Use no início de trabalho em repositório
  não mapeado ou com mapa desatualizado. Não use para requisitos de negócio nem em tarefa trivial já coberta por mapa válido.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Project Discovery

## Objetivo

Entender o projeto como ele é, não como documentos ou padrões sugerem. Não presuma arquitetura (camadas, hexagonal, por feature): registre o que o código mostra. Somente leitura: não altera código, build nem configuração, e não toma decisões: divergências viram perguntas.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Mapa anterior do projeto (por exemplo, `docs/ai/project-map.md`) | Crie um; se existir e estiver válido, atualize só as seções afetadas |
| Script de detecção de stack do projeto | Leia os arquivos de build diretamente |
| Permissão para comandos que usam rede (resolver dependências efetivas) | Use só os arquivos locais e marque versões efetivas como incógnita |

O mapa está desatualizado quando o build, a estrutura de módulos ou a revisão Git mudaram desde a data registrada.

## Fluxo de execução

1. **Stack efetiva:** linguagem, runtime, framework e versões, com a origem de cada valor (arquivo e linha). Valor não resolvido fica como incógnita, nunca como palpite.
2. **Módulos e organização:** módulos do build, ponto de entrada da aplicação, organização do código (por feature, por camada, híbrida) com exemplos de caminhos.
3. **Persistência e integração:** banco e forma de acesso, migrações, mensageria, clientes HTTP, cache.
4. **Contratos:** rotas, OpenAPI, schemas de eventos, consumidores conhecidos.
5. **Configuração:** arquivos e perfis, variáveis de ambiente esperadas (sem copiar valores sensíveis).
6. **Testes e qualidade:** suítes, convenções de nome, comandos, cobertura atual se houver relatório, gates configurados.
7. **Decisões e restrições:** ADRs e status, restrições de plataforma, segurança e organização, dívidas conhecidas.
8. **Divergências** entre o projeto e padrões propostos (do time ou de outras Skills): insumo para decisão, não defeito a corrigir.

## Regras de decisão

- Toda afirmação tem evidência (arquivo e linha, comando e saída) ou é marcada como inferência, com confiança.
- Conteúdo de README e documentação é evidência mais fraca que build e código; em conflito, registre a divergência.
- Ferramentas de contexto (MCP de framework, índices) ajudam, mas o código e o build prevalecem.

## Restrições

- Não copie segredos, tokens ou valores de produção para o mapa.
- Não execute o build nem scripts que alterem estado sem autorização.

## Contrato de saída

Mapa gravado (se a tarefa autoriza escrita) ou apresentado, com `templates/project-map.md`: cabeçalho (data, revisão Git, quem validou), fatos com evidência, inferências, incógnitas com próximo passo, restrições e divergências.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `templates/project-map.md` | Gravar ou atualizar o mapa |
| `references/java-spring-checklist.md` | Projeto Java ou Spring |
