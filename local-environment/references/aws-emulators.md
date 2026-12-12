# Emuladores de AWS

Documentação oficial: LocalStack (https://docs.localstack.cloud/), Floci (https://floci.io/floci/). Licença, serviços cobertos e exigência de token mudam entre versões: confirme na documentação na data da adoção.

## Escolha

| Critério | Observação |
| --- | --- |
| Projeto já usa um emulador | Preserve |
| Serviços necessários | Confira se o emulador cobre cada serviço e cada operação usada |
| Licença e autenticação | Verifique se a imagem exige conta ou token e se isso é aceitável na CI |
| Testes automatizados | Testcontainers tem módulo para LocalStack (`org.testcontainers:testcontainers-localstack` no 2.x; `org.testcontainers:localstack` no 1.x) |

Escolha **um** emulador por projeto; misturar emuladores diferentes gera comportamentos divergentes.

## Compose (LocalStack)

Desde 23/03/2026 o LocalStack distribui uma imagem única que **exige token de autenticação** (`LOCALSTACK_AUTH_TOKEN`, obtido com uma conta, inclusive no plano gratuito); a antiga imagem Community sem conta deixou de receber versões novas. Na CI, o token vem de segredo; sem conta aceitável, use outro emulador.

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

Scripts em `/etc/localstack/init/ready.d` rodam quando o emulador está pronto (por exemplo, `awslocal sqs create-queue --queue-name orders`). Torne-os idempotentes.

## Compose (Floci)

Projeto open source recente, sem exigência de conta; confirme imagem, caminho de health e modos de armazenamento no README oficial (https://github.com/floci-io/floci).

```yaml
services:
  floci:
    image: floci/floci:<versão fixa>
    ports:
      - "127.0.0.1:4566:4566"
    environment:
      FLOCI_STORAGE_MODE: memory     # sem persistência; persistent, hybrid ou wal mantêm dados
      FLOCI_DEFAULT_REGION: us-east-1
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:4566/_floci/health"]
      interval: 5s
      retries: 20
```

## Configuração dos clientes

- Endpoint: `http://localhost:4566` (ou o nome do serviço na rede do compose).
- Credenciais fictícias (`AWS_ACCESS_KEY_ID=test`, `AWS_SECRET_ACCESS_KEY=test`) e região fixa.
- S3 com path-style quando o emulador exigir.
- Spring Cloud AWS: `spring.cloud.aws.endpoint=http://localhost:4566` em perfil local.
- AWS SDK v2 (Java): `.endpointOverride(URI.create("http://localhost:4566"))` só no perfil local.
- Terraform: bloco `endpoints` no provider e `skip_credentials_validation = true` apenas na configuração local.

## Limites

IAM normalmente não é aplicado como na AWS; políticas permissivas passam localmente e falham na nuvem. Valide permissões em conta de desenvolvimento real.
