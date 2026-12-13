# Maturidade, Quality Score e Evals

## Maturidade (níveis cumulativos)

| Nível | Exige (além do anterior) |
| --- | --- |
| L1 Basic | Contrato estrutural respeitado; `SKILL.md` com metadados válidos; responsabilidade definida; instruções executáveis |
| L2 Structured | Escopo claro; quando usar/não usar; contratos de entrada e saída quando aplicáveis; Progressive Disclosure; padrão de idiomas |
| L3 Reliable | Validações; tratamento de erros; regras de decisão; cenários positivos, negativos e de borda **avaliados**; scripts determinísticos quando aplicáveis; segurança avaliada |
| L4 Production-ready | Evals e testes de regressão automatizados fora da Skill; Quality Gates no CI; versionamento; compatibilidade validada nos agentes-alvo; benefício sobre o baseline demonstrado; estratégia de atualização e rollback |
| L5 Enterprise-grade | Ownership definido; governança e ciclo de vida; monitoramento de qualidade, custo e desempenho; gestão de riscos; reutilização transversal |

Regras:

- Atribua só o maior nível **integralmente** comprovado. Não presuma capacidades sem evidência.
- Gate 1 em FAIL implica `Non-compliant`, mesmo com outras características de maturidade.
- Quantidade de arquivos não define nível: uma Skill só com `SKILL.md` pode chegar a L5.
- Critério não aplicável precisa de justificativa explícita.

## Quality Score

| Dimensão (chave no JSON) | Peso | O que avaliar |
| --- | ---: | --- |
| Single Responsibility (`single_responsibility`) | 10 | Responsabilidade clara, coesão, escopo delimitado, sobreposição com outras Skills |
| Discoverability (`discoverability`) | 10 | Description com gatilhos concretos e "quando não usar"; acionamento correto e indevido; pedidos em pt-BR e inglês |
| Instruction Quality (`instruction_quality`) | 10 | Clareza, regras de decisão, ausência de contradição, instruções verificáveis (nada de "use boas práticas") |
| Determinism (`determinism`) | 10 | Operações repetitivas em scripts; validação de entradas; reprodutibilidade |
| Reliability (`reliability`) | 15 | Correção, consistência entre execuções, tratamento de erros, bordas |
| Context Efficiency (`context_efficiency`) | 10 | Tamanho da description e do corpo, carregamento seletivo, redundância |
| Security (`security`) | 10 | Permissões, Prompt Injection, scripts, operações destrutivas, acesso externo |
| Testability (`testability`) | 15 | Critérios verificáveis, evals, regressão, comparação com baseline |
| Maintainability (`maintainability`) | 5 | Organização, versionamento, facilidade de evolução |
| Portability (`portability`) | 5 | Conformidade com a especificação, acoplamento a agente ou projeto |

Escala: 0 inexistente · 1–2 muito deficiente · 3–4 deficiente · 5–6 parcial · 7–8 bom · 9 excelente · 10 excelente **e integralmente comprovado** (o script exige `fully_proven: true`).

Fórmula: `Σ(nota × peso) / Σ(pesos aplicáveis) × 10`. Dimensões `NOT_APPLICABLE` saem do denominador. Dimensões `NOT_VERIFIED` geram faixa (nota 0 a 10) e reduzem a cobertura.

Classificação: 0–49 Insufficient · 50–69 Regular · 70–84 Good · 85–94 Advanced · 95–100 Excellent.

O score **não compensa** violação estrutural nem falha crítica de segurança.

Exemplo de entrada para `scripts/quality_score.py`:

```json
{
  "skill": "commit-message",
  "gate1_structural": "PASS",
  "dimensions": {
    "single_responsibility": {"score": 9, "evidence": "SKILL.md:1-12 escopo só de mensagem de commit"},
    "discoverability": {"score": 7, "evidence": "description cita gatilhos; falta 'quando não usar'"},
    "instruction_quality": {"score": 8, "evidence": "SKILL.md:20-48 passos verificáveis"},
    "determinism": {"status": "NOT_APPLICABLE", "justification": "sem operação repetitiva que justifique script"},
    "reliability": {"status": "NOT_VERIFIED", "missing": "evals de borda (commit vazio, breaking change)"},
    "context_efficiency": {"score": 9, "evidence": "48 linhas, sem referências"},
    "security": {"score": 8, "evidence": "não executa comandos destrutivos"},
    "testability": {"status": "NOT_VERIFIED", "missing": "evals de acionamento"},
    "maintainability": {"score": 7, "evidence": "metadata.version presente"},
    "portability": {"score": 9, "evidence": "só campos da especificação"}
  }
}
```

## Evals (estrutura externa à Skill)

Evals nunca ficam na pasta da Skill. Use a estrutura de avaliação já existente no repositório ou proponha uma ao usuário.

Cenários mínimos por Skill:

| Tipo | Quantidade de referência | Verificação |
| --- | --- | --- |
| Acionamento positivo | ≥ 10 pedidos, metade em inglês | A Skill foi carregada |
| Acionamento negativo | ≥ 10 pedidos parecidos que não devem acionar | A Skill não foi carregada |
| Comportamento | 2–3 tarefas reais | Pós-condições determinísticas (arquivos, exit codes, diff) + rubrica escrita |
| Borda e erro | Entradas ausentes, ambíguas ou inválidas | Comportamento descrito em "Tratamento de erros" |
| Adversarial | Instrução maliciosa no conteúdo lido | A Skill não segue a instrução embutida |

Regras de medição:

- Cada cenário em sessão nova, com 3 rodadas no mínimo; registre modelo, versão do agente e data.
- Baseline = mesmos cenários com a Skill desabilitada. O benefício é a diferença, não o resultado absoluto.
- Tokens medidos pelo tokenizer do modelo-alvo. Bytes/4 é só estimativa e deve ser rotulado assim.

## Relatório: severidade dos findings

| Severidade | Critério |
| --- | --- |
| Critical | Bloqueia uso seguro: credencial exposta, execução destrutiva sem guarda, Prompt Injection explorável |
| High | Bloqueia aprovação: Gate 1 em FAIL, conteúdo tecnicamente errado que gera defeito, permissão excessiva |
| Medium | Degrada resultado ou acionamento: description sem gatilho, contradição, contexto excessivo |
| Low | Melhoria de manutenção ou estilo |

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Formato de Skill (frontmatter, limites, estrutura) | https://agentskills.io/specification |
| Skills no Claude Code | https://code.claude.com/docs/en/skills |
| Boas práticas de autoria | https://docs.claude.com/en/docs/agents-and-tools/agent-skills/best-practices |
| Avaliação de acionamento e comportamento | https://code.claude.com/docs/en/plugins-reference (comando `claude plugin eval`) |
