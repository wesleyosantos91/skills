# Comparações controladas

## O que fixar em toda comparação

JDK (versão e distribuição), framework (versão), arquitetura do processador, sistema operacional, limites de CPU e memória, coletor, dependências externas (mesmo banco, mesmos dados), volume de dados, concorrência, warm-up, duração, número de execuções. Registre a variabilidade e, quando aplicável, intervalo de confiança.

| Comparação | Varia só | Cuidados específicos |
| --- | --- | --- |
| JDK 17 × 21 × 25 | Versão do JDK | Mesmo coletor **explícito** (a ergonomia pode escolher diferente); flags removidas entre versões |
| G1 × ZGC × Shenandoah | Coletor | Mesmo heap máximo; meça CPU total, não só pausa; Shenandoah só em distribuições que o incluem |
| Threads de plataforma × virtual threads | Modelo de threads | Mesmo pool de conexões e limites; carga I/O-bound e CPU-bound separadas |
| Spring MVC × MVC com virtual threads × WebFlux | Stack web | Paridade funcional; mesmo driver (JDBC × R2DBC é outra variável) |
| Spring Boot × Quarkus | Framework | Mesmo contrato e regras, mesma versão de JDK, modo JVM × JVM (nativo é outra comparação) |
| AMD64 × ARM64 (Graviton) | Arquitetura | Mesma imagem multi-arquitetura, mesmo JDK; compare custo, não só velocidade |
| Sem × com AOT cache | Uso do cache | Cache gerado com treino representativo, mesmo JDK e classpath; meça startup, warm-up e regime |
| Tamanhos de container | CPU e memória | Ergonomia muda (Serial com 1 CPU ou menos de 1792 MB no JDK 25): fixe o coletor se ele não é a variável |
| Compact object headers | `-XX:+UseCompactObjectHeaders` | Footprint (heap após GC), CPU e latência; JDK 25 |

## Relato

- Tabela por cenário e degrau, com dispersão.
- O que favorece cada lado e configurações não exploradas.
- Conclusão restrita ao workload medido.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Ergonomia e coletores | https://docs.oracle.com/en/java/javase/25/gctuning/ |
| AOT cache | https://openjdk.org/jeps/514 e https://openjdk.org/jeps/515 |
| Compact object headers | https://openjdk.org/jeps/519 |
| Virtual threads | https://openjdk.org/jeps/444 |
