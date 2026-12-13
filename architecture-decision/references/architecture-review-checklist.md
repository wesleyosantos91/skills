# Checklist de revisão arquitetural

Classifique cada achado como Critical, High, Medium ou Low, com evidência (`arquivo:linha`, diagrama, configuração).

## Fronteiras e dependências

- Responsabilidades dos módulos e serviços claras; dependências apontam para dentro (domínio não depende de infraestrutura).
- Contratos entre serviços explícitos e versionados (OpenAPI, Avro, Protobuf).
- Sem acoplamento por banco compartilhado entre serviços.
- Decisões relevantes registradas em ADR e respeitadas no código; verificadas por testes de arquitetura (por exemplo, ArchUnit em Java) quando possível.

## Dados e consistência

- Dono de cada dado definido; transações com fronteira clara.
- Consistência eventual assumida explicitamente onde há mensageria; idempotência no consumidor.
- Publicação de evento e gravação de estado sem dual-write (Outbox ou equivalente).
- Migrações compatíveis com rollout (expand/contract).

## Resiliência

- Timeout em toda chamada remota; retry só em operação idempotente, com backoff e jitter.
- Circuit breaker e bulkhead onde uma dependência lenta pode esgotar recursos.
- Backpressure em consumidores; DLQ com processo de reprocessamento.

## Configuração e operação (Twelve-Factor)

- Configuração por ambiente fora do código (variáveis de ambiente, secret manager); nenhum segredo no repositório.
- Processos sem estado local; estado em serviços de apoio.
- Build, release e run separados; o mesmo artefato promovido entre ambientes.
- Logs como fluxo de eventos estruturados no stdout.
- Shutdown gracioso: parar de aceitar requisições, concluir as em andamento dentro do prazo, liberar recursos.
- Paridade dev/prod nas dependências (por exemplo, Testcontainers com o banco real).

## Observabilidade e segurança

- SLIs e SLOs para fluxos críticos; métricas, logs e traces correlacionados, com alertas por sintoma e runbook.
- Autenticação e autorização nas bordas; menor privilégio entre serviços, segredos fora do código e dados pessoais minimizados.

## Custo e evolução

- Custo dominante identificado (computação, armazenamento, transferência) e proporcional à carga.
- Pontos de extensão justificados por requisito, não especulação.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Pilares de arquitetura em nuvem (confiabilidade, segurança, custo, desempenho, operação, sustentabilidade) | AWS Well-Architected Framework: https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html |
| Formato e práticas de ADR | https://adr.github.io/ e o modelo MADR: https://adr.github.io/madr/ |
| Configuração, processos e paridade de ambientes | The Twelve-Factor App: https://12factor.net/ |
| Diagramas | `c4-diagrams.md` desta Skill e https://c4model.com/ |
