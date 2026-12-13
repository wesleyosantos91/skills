# Onde ler a evidência de cada ferramenta

O código de saída sozinho não prova que os testes rodaram. Leia a contagem no relatório.

| Ferramenta | Relatório com a contagem | Comportamento sem testes (documentado) |
| --- | --- | --- |
| Maven Surefire / Failsafe | `target/surefire-reports/*.xml` e `target/failsafe-reports/*.xml` (atributos `tests`, `failures`, `errors`, `skipped`) | `failIfNoTests` é `false` por padrão: build passa sem testes. Com `-Dtest=...`, `failIfNoSpecifiedTests` é `true` |
| Gradle 9+ | `build/test-results/<task>/*.xml` e `build/reports/tests/` | A task `test` falha quando há fontes de teste mas nenhum teste é descoberto (`failOnNoDiscoveredTests`); versões anteriores passavam |
| pytest | Resumo final e `--junitxml` | Exit code 5: nenhum teste coletado |
| Jest | Resumo final e `--json` | Falha quando não encontra testes, a menos que use `--passWithNoTests` |

Regras:

- Conte testes executados e compare com o esperado (por exemplo, o teste novo aparece no relatório).
- `skipped` > 0 em teste que comprova critério de aceite: o critério não está comprovado.
- Flag que mascara ausência de testes (`--passWithNoTests`, `failOnNoDiscoveredTests = false`) introduzida no diff é achado a relatar.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Surefire e Failsafe | https://maven.apache.org/surefire/maven-surefire-plugin/test-mojo.html |
| Mudança de comportamento no Gradle 9 | https://docs.gradle.org/current/userguide/upgrading_major_version_9.html |
| Códigos de saída do pytest | https://docs.pytest.org/en/stable/reference/exit-codes.html |
| CLI do Jest | https://jestjs.io/docs/cli |
