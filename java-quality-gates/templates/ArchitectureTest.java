package __BASE_PACKAGE__.architecture; // ajuste ao pacote base do projeto

import static com.tngtech.archunit.lang.syntax.ArchRuleDefinition.noClasses;

import com.tngtech.archunit.core.importer.ImportOption;
import com.tngtech.archunit.junit.AnalyzeClasses;
import com.tngtech.archunit.junit.ArchTest;
import com.tngtech.archunit.lang.ArchRule;

/**
 * Regras de arquitetura iniciais. Derive cada regra de uma decisão documentada do
 * projeto (ADR ou convenção de packages) e cite a fonte no comentário da regra.
 *
 * allowEmptyShould(true) faz a regra passar sem classes elegíveis; relate esse caso
 * como N/A, nunca como aprovação da arquitetura.
 */
@AnalyzeClasses(packages = "__BASE_PACKAGE__", importOptions = ImportOption.DoNotIncludeTests.class)
class ArchitectureTest {

    // Fonte: <ADR ou documento> — o domínio não depende de frameworks nem de tecnologia.
    @ArchTest
    static final ArchRule domain_should_not_depend_on_frameworks = noClasses()
            .that().resideInAPackage("..domain..")
            .should().dependOnClassesThat().resideInAnyPackage(
                    "org.springframework..", "jakarta.persistence..", "javax.persistence..",
                    "software.amazon.awssdk..", "com.amazonaws..", "org.apache.kafka..", "io.awspring..")
            .allowEmptyShould(true);

    // Fonte: <ADR ou documento> — a camada web não acessa persistência diretamente.
    @ArchTest
    static final ArchRule web_should_not_access_persistence_directly = noClasses()
            .that().resideInAPackage("..web..")
            .should().dependOnClassesThat().resideInAPackage("..infrastructure.persistence..")
            .allowEmptyShould(true);
}
