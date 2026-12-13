# Regras ArchUnit (Java)

Documentação oficial: https://www.archunit.org/userguide/html/000_Index.html

## Exemplo (JUnit 5 ou 6)

Dependência: `com.tngtech.archunit:archunit-junit5` (JUnit 5) ou `archunit-junit6` (JUnit 6, a partir do ArchUnit 1.5).

```java
@AnalyzeClasses(packages = "com.example.app", importOptions = ImportOption.DoNotIncludeTests.class)
class ArchitectureTest {

    @ArchTest
    static final ArchRule layers = layeredArchitecture().consideringOnlyDependenciesInLayers()
            .layer("Api").definedBy("..api..")
            .layer("Service").definedBy("..service..")
            .layer("Domain").definedBy("..domain..")
            .layer("Persistence").definedBy("..persistence..")
            .whereLayer("Api").mayNotBeAccessedByAnyLayer()
            .whereLayer("Service").mayOnlyBeAccessedByLayers("Api")
            .whereLayer("Persistence").mayOnlyBeAccessedByLayers("Service")
            .allowEmptyShould(true);

    @ArchTest
    static final ArchRule domainIsolated = noClasses().that().resideInAPackage("..domain..")
            .should().dependOnClassesThat().resideInAnyPackage(
                    "org.springframework.web..", "org.springframework.jdbc..", "jakarta.persistence..")
            .allowEmptyShould(true);

    @ArchTest
    static final ArchRule noCycles = slices().matching("com.example.app.(*)..")
            .should().beFreeOfCycles();

    @ArchTest
    static final ArchRule controllersDoNotUseRepositories = noClasses()
            .that().areAnnotatedWith(RestController.class)
            .should().dependOnClassesThat().haveSimpleNameEndingWith("Repository")
            .allowEmptyShould(true);
}
```

Adapte pacotes e camadas às decisões aceitas do projeto; o exemplo não é a arquitetura recomendada.

## Execução

- Roda como teste JUnit comum (`mvn test` / `gradle test`); nome de classe reservado, por exemplo `*ArchitectureTest`.
- Leia o relatório: regra que passou sem classes avaliadas é N/A.

## Regras com código legado

`FreezingArchRule.freeze(regra)` registra as violações atuais e reprova só as novas. Use para adotar uma regra sem bloquear o time, com plano para reduzir o estoque; nunca para esconder violação nova.

Configuração do store (`src/test/resources/archunit.properties`), conforme o guia oficial:

```properties
freeze.store.default.path=src/test/resources/archunit-store
# padrão false: sem isto, a primeira execução falha por não poder criar o store
freeze.store.default.allowStoreCreation=true
```

- Versione o diretório do store junto com o código; ele é a lista auditável das violações aceitas.
- Na CI, use `freeze.store.default.allowStoreUpdate=false` (pode ser via propriedade de sistema) para que o build não grave violações novas no store.

Versão de referência na data da revisão: ArchUnit 1.5.1 (13/12/2026); confira a mais recente nas releases.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| API de regras, camadas, slices, freeze | ArchUnit User Guide: https://www.archunit.org/userguide/html/000_Index.html |
| Integração com JUnit 5/6 | Mesmo guia, seção "JUnit Support", e https://github.com/TNG/ArchUnit/releases |
| Regras equivalentes em outras stacks | Python: https://import-linter.readthedocs.io/ ; JavaScript/TypeScript: https://github.com/sverweij/dependency-cruiser |
