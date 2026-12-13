# Definition of Done padrão

Use quando o projeto não tiver DoD própria. Se tiver, a do projeto prevalece. Itens condicionais valem só quando aplicáveis; marque "não aplicável" com justificativa.

## Requisitos e comportamento

- [ ] Critérios de aceitação atendidos, cada um com evidência.
- [ ] Casos de sucesso, erro e limite considerados.
- [ ] Nada fora do escopo aprovado.

## Arquitetura e código

- [ ] Decisões arquiteturais vigentes respeitadas.
- [ ] Contratos públicos (API, eventos, esquema) com compatibilidade classificada; mudança incompatível versionada ou com convivência acordada.
- [ ] Sem abstrações ou dependências desnecessárias; novas dependências justificadas.
- [ ] Código legível, com nomes expressivos.

## Testes e qualidade

- [ ] Testes relevantes implementados e executados com PASS.
- [ ] Testes de integração executados quando aplicáveis.
- [ ] Nenhum teste desabilitado sem justificativa.
- [ ] Quality Gates do projeto (cobertura, mutação, regras de arquitetura) executados e aprovados.

Critério de teste obrigatório só é atendido por PASS com evidência. FAIL, SKIP e NOT RUN não satisfazem a obrigação. Ausência de código elegível dá SKIP e não comprova o gate. Documentar a falha é obrigatório, mas não é aprovação.

## Persistência (quando houver mudança de dados)

- [ ] Mudanças de esquema versionadas pela ferramenta de migração do projeto e testadas.
- [ ] Migração compatível com a versão da aplicação ainda em execução durante o deploy (expand/contract) e caminho de rollback conhecido.
- [ ] Transações e desempenho das consultas avaliados.

## Segurança e observabilidade

- [ ] Dados sensíveis fora dos logs; nenhuma credencial no código.
- [ ] Dependências novas sem vulnerabilidade conhecida sem tratamento (scanner do projeto ou base de advisories).
- [ ] Dado pessoal novo com finalidade, base legal e retenção registradas (LGPD).
- [ ] Erros tratados; logs, métricas e traces avaliados quando aplicáveis.

## Performance (quando houver impacto relevante)

- [ ] Indicadores definidos, ambiente e carga documentados, medições antes e depois.

## Trabalho com agentes de IA

- [ ] Escopo autorizado respeitado; nenhum comando destrutivo sem autorização.
- [ ] Nenhum resultado de teste ou benchmark inventado; verificações executadas identificadas.
- [ ] Decisões relevantes explicadas; mudanças arquiteturais com revisão humana.

## Entrega

- [ ] Documentação relevante atualizada.
- [ ] Commit e Pull Request descrevem objetivo, alterações e validações.
- [ ] Revisão humana favorável registrada.

## Política de exceções

Só uma pessoa responsável técnica aprova exceções; o agente pode propor e registrar. Exceção não transforma FAIL, SKIP ou NOT RUN em PASS, não dispensa testes obrigatórios e não autoriza reduzir limites. Cada exceção registra:

1. Critério afetado, fonte e efeito pedido.
2. Justificativa e evidências.
3. Risco residual aceito e medidas compensatórias (ou a ausência delas, justificada).
4. Plano de resolução ou reavaliação, com responsável e prazo ou condição.
5. Decisão, quem aprovou, data e referência verificável; o que não estiver disponível é marcado como tal, nunca inventado.

Mesmo com exceção aprovada, a feature não fica **Concluída** enquanto houver critério obrigatório pendente.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Requisitos verificáveis e palavras-chave (MUST, SHOULD) | RFC 2119 e RFC 8174: https://www.rfc-editor.org/rfc/rfc8174 |
| Cenários BDD | Referência Gherkin: https://cucumber.io/docs/gherkin/reference/ |
| Mensagens de commit | Conventional Commits 1.0.0: https://www.conventionalcommits.org/en/v1.0.0/ |
