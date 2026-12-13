# Imagens Java e Spring Boot

Documentação oficial: camadas e extração do Spring Boot (https://docs.spring.io/spring-boot/reference/packaging/container-images/dockerfiles.html), AOT cache da JVM (JEP 483: https://openjdk.org/jeps/483, JEP 514: https://openjdk.org/jeps/514), Dockerfile (https://docs.docker.com/reference/dockerfile/).

## Dockerfile com camadas e AOT cache

```dockerfile
# syntax=docker/dockerfile:1
ARG BUILD_IMAGE=maven:3.9-eclipse-temurin-25
ARG JAVA_IMAGE=eclipse-temurin:25-jre

FROM ${BUILD_IMAGE} AS build
WORKDIR /workspace
COPY pom.xml ./
RUN --mount=type=cache,target=/root/.m2 mvn -B -ntp dependency:go-offline
COPY src ./src
RUN --mount=type=cache,target=/root/.m2 mvn -B -ntp package -DskipTests
RUN cp target/*.jar application.jar \
    && java -Djarmode=tools -jar application.jar extract --layers --destination /layers

FROM ${JAVA_IMAGE} AS application
WORKDIR /application
RUN chown 10001:10001 /application
USER 10001:10001
COPY --from=build --chown=10001:10001 /layers/dependencies/ ./
COPY --from=build --chown=10001:10001 /layers/spring-boot-loader/ ./
COPY --from=build --chown=10001:10001 /layers/snapshot-dependencies/ ./
COPY --from=build --chown=10001:10001 /layers/application/ ./

# Treino do AOT cache: sobe o contexto e sai (sem conectar em serviços externos)
FROM application AS training
RUN java -XX:AOTCacheOutput=application.aot -Dspring.context.exit=onRefresh -jar application.jar \
    && test -s application.aot

FROM application AS runtime
COPY --from=training --chown=10001:10001 /application/application.aot ./application.aot
EXPOSE 8080
ENTRYPOINT ["java", "-XX:AOTCache=application.aot", "-XX:MaxRAMPercentage=75", "-jar", "application.jar"]
```

- A imagem de build precisa ter o Maven (imagem `maven:*`) ou use o wrapper do projeto (`./mvnw`); uma imagem só com JDK não tem `mvn`.
- Os testes rodam na CI; se rodarem no build da imagem, use `verify` e não `-DskipTests`.
- `-XX:AOTCacheOutput` (treino e criação num passo) exige Java 25+; no Java 24, use `-XX:AOTMode=record` seguido de `-XX:AOTMode=create`. O cache só vale para a mesma JVM e o mesmo classpath: gere-o na própria imagem.
- No treino, desligue o que conecta em serviços externos (listeners de mensageria, inicialização de banco) por propriedades.
- Camadas ordenadas da menos para a mais mutável: dependências mudam pouco, o código muda sempre.

## Memória e CPU

- `-XX:MaxRAMPercentage` define o heap proporcional ao limite do contêiner; deixe espaço para metaspace, threads e buffers diretos.
- Confira o efetivo: `java -XX:+PrintFlagsFinal -version | grep -E "MaxHeapSize|UseContainerSupport"`.

## Alternativas

- Buildpacks (`mvn spring-boot:build-image`) geram imagem em camadas sem Dockerfile.
- Imagem nativa (GraalVM) reduz inicialização e memória, com custo de build e restrições de reflexão: decisão a medir.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Extração em camadas, `spring.context.exit`, Buildpacks | https://docs.spring.io/spring-boot/reference/packaging/container-images/ |
| AOT cache (`AOTCache`, `AOTCacheOutput`, `AOTMode`) | JEP 483, 514 e 515: https://openjdk.org/jeps/483 e https://openjdk.org/jeps/514 |
| Ergonomia de memória em contêiner (`MaxRAMPercentage`) | Documentação do `java` da versão em uso: https://docs.oracle.com/en/java/javase/ |
| Imagens Temurin e tags | https://hub.docker.com/_/eclipse-temurin |
| Imagem nativa | https://www.graalvm.org/latest/reference-manual/native-image/ |
