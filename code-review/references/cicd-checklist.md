# Checklist de revisão de CI/CD

## Estrutura

- Jobs com responsabilidade clara; dependências entre jobs explícitas; paralelização onde não há dependência.
- Cache de dependências com chave baseada no lockfile.
- Gatilhos corretos (PR, push na branch principal, tags) e filtros por caminho quando o repositório tem várias unidades.
- Timeouts definidos; nenhum job pode rodar indefinidamente.

## Quality Gates no pipeline

- Lint, testes, cobertura, scan de dependências e de segredos, build da imagem.
- Falha de gate falha o pipeline; nenhum `continue-on-error` ou `|| true` escondendo falha.
- Relatórios publicados como artefato.

## Segurança

- Credenciais de nuvem por OIDC, sem chaves de longa duração em secrets.
- `permissions` mínimas por job (por exemplo, `contents: read` por padrão).
- Actions de terceiros fixadas por SHA ou versão revisada; nada de `@main`.
- Secrets nunca impressos; sem `pull_request_target` com checkout do código do PR.

## Infraestrutura como código

- `plan` em Pull Request com o resultado visível; `apply` só após merge e aprovação.
- State remoto com lock; nada de state no repositório.

## Deploy e rollback

- Estratégia declarada (rolling, blue/green, canary) e promoção entre ambientes (dev → staging → prod) com aprovação onde exigido.
- Rollback automatizado ou procedimento documentado, disparado por alarme ou health check.
- Artefato imutável promovido entre ambientes, não reconstruído.

Classifique os achados com `severity-matrix.md`.
