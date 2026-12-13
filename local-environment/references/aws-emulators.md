# Emuladores de AWS

Documentação oficial: AWS Emulator (https://docs.aws.amazon.com/emulator/latest/userguide/what-is-service.html; anúncio de GA: https://aws.amazon.com/about-aws/whats-new/2026/11/aws-emulator-now-available/), LocalStack (https://docs.localstack.cloud/). Licença, serviços cobertos, forma de instalação e exigência de conta mudam entre versões: confirme na documentação na data da adoção. Informações abaixo verificadas em 12/12/2026.

## Escolha

| Critério | AWS Emulator | LocalStack |
| --- | --- | --- |
| Mantenedor e licença | AWS, em disponibilidade geral (GA) desde 11/11/2026; CC0 1.0 (exceto `vendor/`, Apache 2.0) | LocalStack; exige conta e `LOCALSTACK_AUTH_TOKEN` desde 23/03/2026 (há plano gratuito) |
| Execução | Binário nativo só em Linux (x86_64 e aarch64); em macOS e Windows, imagem Docker **construída localmente** (não há imagem publicada) | Imagem Docker publicada |
| Endpoint | HTTPS em `127.0.0.1:9297`, certificado autoassinado novo a cada início | HTTP em `localhost:4566` |
| Credenciais | Geradas a cada execução (conta `000000000000`) | Fictícias e fixas |
| Estado | Só em memória; reiniciar zera tudo | Configurável |
| Scripts de inicialização | Não documentados; provisione depois do health check | `/etc/localstack/init/ready.d` |
| Testcontainers | Sem módulo oficial | `org.testcontainers:testcontainers-localstack` (2.x) ou `org.testcontainers:localstack` (1.x) |
| Operação não implementada | HTTP 501 `NotImplemented` | Varia por serviço |

Projeto que já usa um emulador: preserve. Projeto novo: confira se cada serviço **e cada operação** usada está coberta (o AWS Emulator publica a fidelidade por serviço a cada release, em https://github.com/aws/aws-emulator/releases) e se a exigência de conta é aceitável na CI. Escolha **um** emulador por projeto; misturar emuladores gera comportamentos divergentes.

## AWS Emulator

Instalação no Linux (pacotes oficiais) e verificação:

```bash
sudo dnf install -y https://downloads.aws.com/aws-emulator/packages/aws-emulator/LTS/latest/aws-emulator-x86_64.rpm
aws-emulator -v
aws-emulator                       # HTTPS em 127.0.0.1:9297; -p muda a porta
```

`LTS/latest` muda com o tempo: para builds reproduzíveis, registre a versão instalada (`aws-emulator -v`). Em macOS e Windows, construa a imagem com o Dockerfile do guia oficial (https://docs.aws.amazon.com/emulator/latest/userguide/getting-started-docker.html) e rode com o diretório de estado montado, porque certificado e credenciais são gravados nele:

```bash
docker build -t aws-emulator .
docker run --rm --memory=2g --memory-swap=2g -p 127.0.0.1:9297:9297 \
  -e HOME="$HOME" -v "$HOME/.aws/emulator:$HOME/.aws/emulator" aws-emulator -p 9297
```

Configuração dos clientes (macOS/Linux), apontando para os arquivos gerados pela execução:

```bash
unset AWS_ACCESS_KEY_ID AWS_SECRET_ACCESS_KEY AWS_SESSION_TOKEN AWS_PROFILE
export AWS_ENDPOINT_URL=https://127.0.0.1:9297
export AWS_SHARED_CREDENTIALS_FILE=~/.aws/emulator/9297/emulator_credentials
export AWS_CONFIG_FILE=~/.aws/emulator/9297/config
export AWS_CA_BUNDLE=~/.aws/emulator/9297/ca.pem
export AWS_EC2_METADATA_DISABLED=true
export AWS_DISABLE_HOST_PREFIX_INJECTION=true
export AWS_REGION=us-east-1 AWS_DEFAULT_REGION=us-east-1
aws sts get-caller-identity        # deve mostrar a conta 000000000000
```

- **Java:** a JVM não lê `AWS_CA_BUNDLE`; use o `truststore.p12` gerado no mesmo diretório via `JAVA_TOOL_OPTIONS`, conforme a tabela de SDKs da documentação (https://docs.aws.amazon.com/emulator/latest/userguide/point-sdk-to-emulator.html). Node.js usa `NODE_EXTRA_CA_CERTS`.
- **Health:** `curl --cacert ~/.aws/emulator/9297/ca.pem https://127.0.0.1:9297/__admin/health` responde `200 ok`. É a única rota de controle: não há reset por API nem readiness de recursos; crie filas, tópicos e tabelas depois do health e espere o estado do recurso quando a API tiver estados (por exemplo, tabela DynamoDB em `CREATING`).
- **Estado:** só em memória; parar o processo apaga tudo. Bom para testes isolados; não serve para manter dados entre sessões.
- **Telemetria:** ligada por padrão; desligue com `--telemetry off` ou `EMULATOR_TELEMETRY=off` se a política do projeto exigir.
- **Fora do escopo:** testes de carga e uso de longa duração não são testados pela AWS. GA vale para o emulador como ferramenta de desenvolvimento; ele nunca substitui teste na AWS nem serve para produção.

## LocalStack

```yaml
services:
  localstack:
    image: localstack/localstack:<versão fixa>
    ports:
      - "127.0.0.1:4566:4566"
    environment:
      SERVICES: sqs,sns,s3,dynamodb
      LOCALSTACK_AUTH_TOKEN: ${LOCALSTACK_AUTH_TOKEN:?defina no .env}
    volumes:
      - ./infra/local/aws-init:/etc/localstack/init/ready.d:ro
    healthcheck:
      test: ["CMD", "curl", "-fsS", "http://localhost:4566/_localstack/health"]
      interval: 5s
      retries: 20
```

- O token vem de segredo (na CI) ou do `.env` local, nunca versionado.
- Scripts em `/etc/localstack/init/ready.d` rodam quando o emulador está pronto (por exemplo, `awslocal sqs create-queue --queue-name orders`); torne-os idempotentes.
- Clientes: endpoint `http://localhost:4566` (ou o nome do serviço na rede do compose), credenciais fictícias (`AWS_ACCESS_KEY_ID=test`, `AWS_SECRET_ACCESS_KEY=test`), região fixa, S3 com path-style quando necessário.

## Configuração por stack (qualquer emulador)

- Spring Cloud AWS: `spring.cloud.aws.endpoint` apontando para o emulador, só no perfil local.
- AWS SDK v2 (Java): `.endpointOverride(URI.create(...))` só no perfil local, ou a variável `AWS_ENDPOINT_URL`.
- Terraform: bloco `endpoints` no provider e `skip_credentials_validation = true` apenas na configuração local.

## Limites comuns

- **IAM não é avaliado como na AWS:** o AWS Emulator nunca nega requisição assinada com a própria chave e não aplica políticas de recurso, de KMS nem de bucket. Política permissiva passa localmente e falha na nuvem. Não use emulador para provar segurança; valide permissões em conta de desenvolvimento real.
- **Região e conta:** o AWS Emulator aceita qualquer região e conta, mas não separa recursos por elas.
- Throttling, cotas e falhas regionais não devem ser presumidos como simulados; teste-os na AWS.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Serviços e operações suportados, instalação, variáveis | AWS Emulator User Guide: https://docs.aws.amazon.com/emulator/latest/userguide/what-is-service.html |
| Cobertura e configuração do LocalStack, token e planos | https://docs.localstack.cloud/ |
| Endpoint customizado por SDK (`AWS_ENDPOINT_URL`, por serviço) | https://docs.aws.amazon.com/sdkref/latest/guide/feature-ss-endpoints.html |
| Comportamento real do serviço (para comparar com o emulador) | Developer Guide do serviço em https://docs.aws.amazon.com/ |
