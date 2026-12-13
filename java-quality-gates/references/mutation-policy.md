# Política de mutation testing

Cobertura diz o que foi executado; mutation testing diz se os testes **detectariam** uma mudança de comportamento.

## Meta

Use a meta do projeto. Sem meta declarada, proponha mutation score mínimo de 90% e registre como proposta. A decisão da meta é do responsável técnico, registrada; nunca a reduza para aprovar uma mudança.

## Triagem de mutantes sobreviventes

| Onde | Prioridade | Ação |
| --- | --- | --- |
| Regras de domínio | Crítica | Escreva um teste que falhe com a mutação aplicada |
| Serviços de aplicação | Relevante | Idem, priorizando decisões e cálculos |
| Adaptadores (web, mensageria, persistência) | Média | Teste de contrato ou de integração adequado, se o comportamento importar |
| DTO, configuração, código gerado | Baixa | Pode ser excluído do escopo, **com justificativa registrada** |

Para cada mutante `SURVIVED`:

1. Leia o mutador e a linha (`mutations.xml`).
2. Pergunte que comportamento a mutação altera e qual asserção deveria percebê-lo.
3. Proponha ou escreva o teste; reexecute o PIT no escopo e confirme que o mutante morreu.
4. Mutante equivalente (não altera comportamento observável): registre como tal, com o motivo. Não o use para justificar exclusões amplas.

## Proibido

- Excluir classes ou pacotes para subir o score.
- Asserções triviais que só exercitam o código (por exemplo, `assertNotNull` sem verificar o valor).
- Reduzir `mutationThreshold`.

## Saída

| Classe:linha | Mutador | Estado | Teste proposto ou justificativa |
| --- | --- | --- | --- |

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Mutadores, estados (`SURVIVED`, `NO_COVERAGE`, `TIMED_OUT`) e opções | https://pitest.org/quickstart/mutators/ e https://pitest.org/quickstart/maven/ |
| Plugin JUnit 5/6 | https://github.com/pitest/pitest-junit5-plugin |
| Contadores do JaCoCo (linha × branch) | https://www.jacoco.org/jacoco/trunk/doc/counters.html |
