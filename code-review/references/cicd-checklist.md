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

## GitHub Actions: armadilhas frequentes

- **Script injection:** não interpole `${{ github.event.* }}` (título de PR, branch, corpo de issue) direto em `run:`; passe por variável de ambiente (`env: TITLE: ${{ github.event.pull_request.title }}` e use `"$TITLE"`).
- `actions/checkout` com `persist-credentials: false` quando o job não precisa fazer push.
- `concurrency` com `cancel-in-progress` em PRs para não acumular execuções.
- Workflows disparados por `pull_request_target` ou `workflow_run` rodam com segredos: nunca executam código do PR.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Endurecimento de GitHub Actions (permissões, script injection, `pull_request_target`, pin por SHA) | https://docs.github.com/en/actions/reference/security/secure-use |
| OIDC para nuvem | https://docs.github.com/en/actions/concepts/security/openid-connect |
| Avaliação automática de práticas do repositório | OpenSSF Scorecard: https://scorecard.dev/ |
| Proveniência de build | https://slsa.dev/ |
