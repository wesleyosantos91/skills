# Guia de refatoração segura

## Sinal → transformação → cuidado

| Sinal | Transformação (nome do catálogo de Fowler) | Cuidado que preserva o comportamento |
| --- | --- | --- |
| Método longo com níveis misturados | Extract Function | Mantenha a ordem dos efeitos colaterais |
| Condicionais aninhadas | Replace Nested Conditional with Guard Clauses | Confira os ramos `else` implícitos |
| `switch` sobre tipo repetido em vários lugares | Replace Conditional with Polymorphism | Só com variantes estáveis; senão, `switch` exaustivo sobre tipo `sealed` |
| Interface com uma única implementação e sem dublê de teste | Inline Class / remover a abstração | Não remova se for fronteira de módulo ou porta de teste |
| Parâmetros que sempre andam juntos | Introduce Parameter Object (em Java, `record`) | Atenção a `equals`/`hashCode` em coleções |
| Variável temporária usada uma vez | Inline Variable | Não inline expressão cara ou com efeito colateral |
| Código morto | Remove Dead Code | Confirme ausência de uso por reflexão, configuração ou consumidor externo |

Regra de três para extrair duplicação é convenção (Fowler), não norma.

## Java: recursos que simplificam, com a versão mínima (JEP final)

| Recurso | Java | JEP |
| --- | --- | --- |
| `var` local | 10 | 286 |
| Text blocks | 15 | 378 |
| `record` | 16 | 395 |
| `sealed` | 17 | 409 |
| `switch` com pattern matching, record patterns | 21 | 441, 440 |
| `getFirst()`/`getLast()` em coleções sequenciadas | 21 | 431 |
| Variáveis e padrões sem nome (`_`) | 22 | 456 |

Use só o que a versão de Java **do projeto** suporta; não suba a versão para simplificar. `Optional` é destinado principalmente a tipo de retorno (API Note do Javadoc); não use em campo ou parâmetro.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Catálogo de refatorações com mecânica passo a passo | https://refactoring.com/catalog/ |
| Recursos da linguagem Java por versão | https://openjdk.org/jeps/0 (índice de JEPs) |
| Contrato de `Optional` | https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Optional.html |
