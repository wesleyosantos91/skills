---
name: container-image
description: >-
  Independente de linguagem; referências para Java (camadas do Spring Boot e AOT
  cache da JVM), Go, Python e Node. Cria e revisa Dockerfiles e imagens de
  contêiner: multi-stage, base mínima com versão fixa, usuário não root, cache de
  build, .dockerignore, sem segredos, healthcheck, sinal de parada e varredura de
  vulnerabilidades. Use ao criar ou otimizar Dockerfile, reduzir imagem, acelerar
  inicialização, passar segredo no build (ARG, --secret) ou revisar segurança de
  contêiner, inclusive dúvida pontual sobre uma instrução do Dockerfile. Não use para orquestração
  (Kubernetes, ECS) nem para ambiente local com compose.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Container Image

## Objetivo

Imagens pequenas, reprodutíveis e seguras, que sobem rápido e param de forma limpa.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Linguagem, versão do runtime e ferramenta de build | Descubra pelo build; a versão da imagem acompanha a do projeto |
| Dockerfile e `.dockerignore` existentes | Crie a partir dos exemplos das referências |
| Requisitos da plataforma (porta, usuário, arquitetura, registry) | Pergunte; sem resposta, use porta e UID documentados no Dockerfile |
| Scanner de vulnerabilidades do projeto | Use Trivy ou Grype localmente; registre se não pôde rodar |

## Fluxo de execução

1. **Multi-stage:** estágio de build com o toolchain e estágio de runtime só com o necessário para executar.
2. **Base:** mínima (`-slim`, `distroless`, `scratch` para binário estático) e com versão fixa; digest (`@sha256:`) quando a reprodutibilidade importa.
3. **Cache:** copie manifestos de dependência antes do código; use `RUN --mount=type=cache` para o cache do gerenciador de pacotes.
4. **Usuário:** UID não root fixo (`USER 10001:10001`), arquivos com dono correto (`COPY --chown`).
5. **Sem segredos:** nada de `.env`, chaves ou `ARG` com senha; segredo de build com `RUN --mount=type=secret`.
6. **Execução:** `ENTRYPOINT` em forma exec (JSON) para o processo receber `SIGTERM`; aplicação com graceful shutdown.
7. **Saúde:** healthcheck pela plataforma (probes) ou `HEALTHCHECK` quando não houver orquestrador.
8. **Verificação:** `docker build`, a imagem sobe e responde, o processo roda como não root (`docker run --rm <img> id`), tamanho registrado, varredura sem vulnerabilidade crítica sem plano.

## Regras de decisão

- Tag `latest` nunca em `FROM`.
- Download no build (`ADD <url>`) só com `--checksum=sha256:...`.
- Uma aplicação por imagem; configuração por variável de ambiente, nunca embutida.
- Imagem distroless não tem shell: depuração com imagem `:debug` ou contêiner efêmero, não instalando ferramentas na imagem final.
- Lint do Dockerfile com `hadolint` ou com `docker build --check` (checks do BuildKit), quando disponíveis.
- Plataforma explícita: com runtime em arquitetura diferente da máquina de build (por exemplo, ARM no servidor), `docker buildx build --platform linux/amd64,linux/arm64`.
- Supply chain, quando o projeto exigir: SBOM e proveniência no build (`docker buildx build --sbom=true --provenance=mode=max`) e labels OCI (`org.opencontainers.image.source`, `.revision`).
- O processo principal trata `SIGTERM` (Java e Go tratam; Node e scripts de shell precisam de handler ou de init).

## Restrições

- Não publique imagem (push) sem autorização.
- Não desabilite a verificação de TLS nem instale pacotes sem versão no runtime.

## Contrato de saída

Dockerfile e `.dockerignore`, decisões (base, usuário, cache), comandos de build e execução com resultado, tamanho da imagem e resultado da varredura.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/java-jvm.md` | Aplicação Java ou Spring Boot (camadas, AOT cache, flags de memória) |
| `references/other-languages.md` | Go, Python ou Node; sinais no Node |

Dúvidas fora das referências: cada uma termina com "Onde buscar", que aponta a documentação oficial (Dockerfile reference, Docker Build, imagens oficiais).
