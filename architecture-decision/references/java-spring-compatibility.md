# Compatibilidade Java e Spring Boot

Os valores abaixo são um ponto de partida para a conversa, **não** a fonte da verdade: confirme na página oficial de requisitos de sistema da versão exata do Spring Boot (documentação de referência, seção "System Requirements") e nas notas de versão, registrando a data da consulta.

## Política recomendada

| Situação | Conduta |
|---|---|
| Projeto novo | Java 25 (LTS) como baseline |
| Projeto existente com Java 25 | Preservar |
| Projeto existente com Java 17 ou 21 (LTS) | Preservar; avaliar a migração por um plano de upgrade, só com aprovação |
| Projeto com Java não LTS | Identificar o risco (suporte curto) e recomendar avaliação; não alterar |
| Upgrade de Java ou de Spring Boot | Sempre com aprovação explícita, plano e testes de regressão |

Ferramentas de detecção e setup só informam e avisam; nunca alteram o runtime do app.

## Pontos de atenção (confirmar na documentação oficial)

- Spring Boot 3.x e 4.x exigem no mínimo Java 17; o suporte às versões mais novas de Java depende da versão de manutenção do Boot. Exemplo verificado em 13/12/2026: Spring Boot 4.2.0 exige Java 17 ou superior, é compatível até o Java 27 e exige Spring Framework 7.1.0+.
- Plugins de build e ferramentas leem o class file do Java alvo: confira o suporte de JaCoCo, PIT, ArchUnit, Mockito e Byte Buddy à versão de Java do app antes de declarar compatibilidade.
- Toolchains Maven: o JDK que compila pode diferir do JDK no PATH; use `mvn -v` (e o `maven-toolchains-plugin`, se configurado) para registrar o efetivo.
- Virtual Threads (Java 21+) e outras capacidades da plataforma são decisões arquiteturais, não efeitos automáticos do upgrade.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Versão mínima e máxima de Java por versão do Spring Boot | https://docs.spring.io/spring-boot/system-requirements.html (na versão exata) |
| Linhas suportadas e prazos | API oficial: https://api.spring.io/projects/spring-boot/generations (cabeçalho `Accept: application/hal+json`) |
| Roteiro de suporte do JDK | https://www.oracle.com/java/technologies/java-se-support-roadmap.html |
