# Vale a pena migrar?

## Análise de viabilidade

| Pergunta | Evidência exigida |
| --- | --- |
| Qual problema real a migração resolve? | Métrica atual (startup, RSS, custo, incidentes, tempo de entrega) |
| O problema pode ser resolvido sem trocar o framework? | Resultado de alternativas: upgrade, AOT cache/CDS, Spring AOT, native image, ajuste de JVM ou de container |
| Qual o ganho esperado e medido? | Protótipo com paridade funcional comparado ao original, no mesmo ambiente |
| Qual o custo? | Esforço estimado por módulo, reescrita de testes, treinamento, ferramentas, CI e imagens |
| Qual o risco? | Integrações críticas, bibliotecas sem equivalente, conhecimento do time, prazo |
| É reversível? | Estratégia incremental com rollback por etapa |
| O ecossistema de destino cobre o que é usado? | Lista de extensões e bibliotecas necessárias, com versão |

## Matriz de decisão (preencha com notas e pesos do contexto)

| Critério | Peso | Ficar | Migrar | Evidência |
| --- | --- | --- | --- | --- |
| Ganho técnico medido | | | | |
| Custo de migração | | | | |
| Risco de regressão | | | | |
| Ecossistema e suporte | | | | |
| Conhecimento do time | | | | |
| Custo operacional futuro | | | | |

## Recomendações possíveis

- **Não migrar:** ganho pequeno ou não comprovado, custo alto, alternativa mais barata resolve.
- **Migrar parcialmente:** serviços novos ou específicos (por exemplo, funções com startup crítico) no destino; legado permanece.
- **Migrar:** ganho medido relevante, custo aceito, estratégia incremental viável.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Desempenho do Quarkus (metodologia) | https://quarkus.io/guides/performance-measure |
| AOT cache e CDS no Spring Boot | https://docs.spring.io/spring-boot/reference/packaging/aot-cache.html |
| Native image no Spring Boot | https://docs.spring.io/spring-boot/reference/packaging/native-image/index.html |
