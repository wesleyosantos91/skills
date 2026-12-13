# Mudanças que quebram ou mudam comportamento (8 → 25)

| Salto | Mudança | JEP | Como detectar | Ação |
| --- | --- | --- | --- | --- |
| 8 → 9+ | Sistema de módulos; class loaders bootstrap/platform/application | 261 | Código que faz cast do system class loader para `URLClassLoader` falha | Use APIs públicas de carregamento |
| 8 → 9+ | G1 vira o coletor padrão em máquina server-class | 248 | Ergonomia diferente | Confirme o coletor efetivo |
| 8 → 9+ | Logging unificado substitui `-XX:+PrintGCDetails` e afins | 158, 271 | JVM recusa ou avisa sobre flags antigas | Migre para `-Xlog:gc*` |
| 8 → 11 | Módulos Java EE e CORBA removidos (JAXB, JAX-WS, JAF, `javax.annotation`) | 320 | `jdeps`; `NoClassDefFoundError` em `javax.xml.bind` | Dependências explícitas (Jakarta XML Binding etc.) |
| 11 → 14 | CMS removido | 363 | `-XX:+UseConcMarkSweepGC` | Escolha outro coletor com medição |
| 11 → 16/17 | Encapsulamento forte de internals; `--illegal-access` sem efeito | 396, 403 | `InaccessibleObjectException` | Atualize bibliotecas; `--add-opens` como paliativo |
| 11 → 17 | Security Manager depreciado para remoção | 411 | Avisos | Planeje a remoção |
| 17 → 18 | UTF-8 como charset padrão | 400 | Texto lido ou escrito sem charset explícito em sistemas com outro padrão | Declare charset; teste arquivos e integrações |
| 17 → 18 | Finalização depreciada para remoção | 421 | `finalize()` no código | `Cleaner` ou try-with-resources |
| 17 → 21 | Virtual threads finais | 444 | Novo recurso, não quebra | Avalie com medição |
| 17 → 21 | Aviso ao carregar agente dinamicamente | 451 | Aviso no log de ferramentas que fazem attach | `-XX:+EnableDynamicAgentLoading` ou agente na inicialização |
| 21 → 23 | ZGC geracional como padrão do ZGC | 474 | — | Meça |
| 21 → 24 | ZGC não geracional removido; `-XX:+ZGenerational` obsoleta | 490 | Aviso de flag obsoleta | Remova a flag |
| 21 → 24 | Security Manager permanentemente desabilitado | 486 | `System.setSecurityManager` lança exceção | Remova o uso |
| 21 → 24 | Avisos de JNI restrito e de acesso a memória por `sun.misc.Unsafe` | 472, 498 | Avisos no log | Atualize bibliotecas; `--enable-native-access` quando legítimo |
| 21 → 24 | `synchronized` não fixa virtual threads | 491 | — | Revise contornos feitos para o 21 |
| 24 → 25 | Porta x86 32 bits removida | 503 | Imagem ou build 32 bits | Use 64 bits |
| 24 → 25 | Compact object headers vira produto (desligado por padrão) | 519 | — | Opcional, com medição |
| 24 → 25 | Ergonomia e perfil de métodos do AOT cache | 514, 515 | — | Opcional para startup |

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Guia de migração do JDK 25 (mudanças, APIs e ferramentas removidas) | https://docs.oracle.com/en/java/javase/25/migrate/index.html |
| Cada JEP | https://openjdk.org/jeps/<número> |
| Notas de versão do JDK 25 | https://www.oracle.com/java/technologies/javase/25-relnote-issues.html |
