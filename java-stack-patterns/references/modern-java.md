# Java moderno

Documentação oficial: JEPs (https://openjdk.org/jeps/0), recursos por versão (https://docs.oracle.com/en/java/javase/). Confirme se o recurso é final ou preview na versão do projeto.

| Recurso | Final desde | Uso |
| --- | --- | --- |
| Records | 16 | DTOs, value objects, chaves compostas |
| Sealed classes | 17 | Hierarquias fechadas (resultados, estados) |
| Pattern matching em `switch` | 21 | Despacho exaustivo sobre tipos sealed |
| Record patterns | 21 | Desestruturação em `switch` e `instanceof` |
| Virtual Threads | 21 | I/O bloqueante com muita concorrência |
| Sequenced collections | 21 | `getFirst()`, `getLast()`, `reversed()` |
| Unnamed variables `_` | 22 | Variáveis e padrões não usados |
| Stream gatherers | 24 | Operações intermediárias customizadas |
| Corpo de construtor flexível (validação antes de `super(...)`) | 25 | Validar argumentos antes de delegar |
| Import de módulo (`import module java.base;`) e arquivos-fonte compactos | 25 | Scripts e protótipos |
| Scoped values | 25 | Substituto de `ThreadLocal` imutável para Virtual Threads |
| Structured concurrency | preview (25) | Subtarefas com ciclo de vida conjunto |

## Records e sealed

```java
public record Money(BigDecimal amount, Currency currency) {
    public Money {
        Objects.requireNonNull(amount);
        Objects.requireNonNull(currency);
        if (amount.scale() > currency.getDefaultFractionDigits()) {
            throw new IllegalArgumentException("escala inválida para " + currency);
        }
    }
}

public sealed interface PaymentResult permits Approved, Declined, Pending {}
public record Approved(String authorizationId) implements PaymentResult {}
public record Declined(String reason) implements PaymentResult {}
public record Pending(String trackingId) implements PaymentResult {}

String message(PaymentResult result) {
    return switch (result) {            // exaustivo: sem default
        case Approved a -> "Aprovado: " + a.authorizationId();
        case Declined(var reason) -> "Recusado: " + reason;
        case Pending _ -> "Pendente";                // `_`: variável não usada (Java 22+)
    };
}
```

## Virtual Threads

- Ganho em I/O bloqueante com alta concorrência; não aumentam CPU nem o limite de conexões do banco (o pool continua sendo o gargalo).
- Não use pool de Virtual Threads: crie uma por tarefa (`Executors.newVirtualThreadPerTaskExecutor()`).
- Até o Java 23, `synchronized` com I/O dentro fixa (pin) a thread de plataforma; a partir do Java 24 (JEP 491) isso não acontece mais. Em versões anteriores, prefira `ReentrantLock` nesses trechos.
- `ThreadLocal` grande por thread multiplica memória; prefira scoped values (Java 25).

## Structured concurrency (preview no Java 25, JEP 505)

```java
// Requer --enable-preview. API do Java 25; versões anteriores tinham ShutdownOnFailure, removida.
OrderDetail detail(String orderId) throws InterruptedException {
    try (var scope = StructuredTaskScope.open()) {      // padrão: falha se qualquer subtarefa falhar
        Subtask<Order> order = scope.fork(() -> orders.find(orderId));
        Subtask<Payment> payment = scope.fork(() -> payments.find(orderId));
        scope.join();                                    // lança FailedException se alguma falhar
        return new OrderDetail(order.get(), payment.get());
    }
}
```

Como é preview, a API muda entre versões (o JDK 26 trouxe nova rodada de preview): confira o JEP da versão do projeto antes de usar. Em produção sem `--enable-preview`, use `ExecutorService` de Virtual Threads com `try-with-resources`.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Recursos por versão e estado (final, preview) | JEPs: https://openjdk.org/jeps/0 e a página de cada JDK em https://openjdk.org/projects/jdk/ |
| API do JDK | https://docs.oracle.com/en/java/javase/ |
