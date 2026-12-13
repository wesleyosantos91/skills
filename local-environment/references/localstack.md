# LocalStack (emulação de AWS)

Verificado em 13/12/2026 na documentação oficial e executando a imagem `localstack/localstack:2026.11.3` (build de 09/12/2026). Planos, preços e recursos por plano mudam: confirme em https://docs.localstack.cloud/aws/licensing/ na data da adoção.

## Licença e token (obrigatório)

- A imagem exige `LOCALSTACK_AUTH_TOKEN`. Sem token, a 2026.11.3 encerra com **exit code 55** ("License activation failed! ... No credentials were found in the environment").
- Tipos de token: **Developer Token** (individual, para a estação de trabalho) e **CI Auth Token** (do workspace, gerenciado por administradores, para pipelines). Na CI, use o CI Auth Token, nunca o token pessoal.
- Planos comerciais: Base, Ultimate e Enterprise. O plano gratuito Hobby **proíbe uso comercial**: projeto de empresa precisa de plano pago.
- Nome da imagem: `localstack/localstack` (as tags publicadas em `localstack/localstack-pro` são as mesmas).

## Recursos por plano (licensing, 13/12/2026)

| Recurso | Hobby | Base | Ultimate | Enterprise |
| --- | --- | --- | --- | --- |
| Uso comercial | Não | Sim | Sim | Sim |
| Persistência local de estado (`PERSISTENCE=1`) | Não | Sim | Sim | Sim |
| Cloud Pods (snapshot de estado compartilhável) | Não | 300 MB por workspace | 3 GB por workspace | 5 GB por usuário |
| Avaliação de políticas IAM (`ENFORCE_IAM=1`) | Não | Básica | Avançada | Sim |
| Uso em CI | Sim | Sim | Sim | Sim |
| Initialization hooks | Sim | Sim | Sim | Sim |

## Compose

```yaml
services:
  localstack:
    image: localstack/localstack:2026.11.3          # versão fixa; atualize de forma deliberada
    ports:
      - "127.0.0.1:4566:4566"
    environment:
      LOCALSTACK_AUTH_TOKEN: ${LOCALSTACK_AUTH_TOKEN:?defina no .env (Developer Token)}
      PERSISTENCE: "1"                               # planos pagos; remova se não quiser estado entre reinícios
      ENFORCE_IAM: "1"                               # planos pagos; políticas IAM avaliadas localmente
    volumes:
      - ./infra/local/aws-init:/etc/localstack/init/ready.d:ro
      - localstack-data:/var/lib/localstack
      # - /var/run/docker.sock:/var/run/docker.sock  # só para serviços que criam contêineres (Lambda), com confirmação
    healthcheck:
      # a imagem não tem curl nem wget; python3 está disponível
      test: ["CMD", "python3", "-c", "import urllib.request; urllib.request.urlopen('http://localhost:4566/_localstack/health', timeout=3)"]
      interval: 5s
      timeout: 5s
      retries: 30

volumes:
  localstack-data:
```

O comando do healthcheck foi conferido na imagem (presença de `python3`; ausência de `curl` e `wget`); não foi executado contra uma instância licenciada, porque a verificação não usou token.

## Inicialização

- Diretórios em `/etc/localstack/init/`: `boot.d`, `start.d`, `ready.d` (o mais usado: serviços prontos) e `shutdown.d`.
- Scripts `.sh` (executáveis, com shebang) ou `.py`. `awslocal` e `aws` vêm na imagem.
- Torne os scripts idempotentes: com persistência ligada, eles rodam de novo sobre estado existente.

```bash
#!/bin/bash
set -euo pipefail
awslocal sqs create-queue --queue-name orders
awslocal sns create-topic --name order-events
awslocal s3api create-bucket --bucket orders-docs
awslocal dynamodb create-table --table-name orders \
  --attribute-definitions AttributeName=id,AttributeType=S \
  --key-schema AttributeName=id,KeyType=HASH --billing-mode PAY_PER_REQUEST
```

`create-queue` e `create-topic` com o mesmo nome e atributos são idempotentes na API da AWS; para bucket e tabela, verifique a existência antes ou ignore só o erro de "já existe".

- Estado dos hooks: `GET http://localhost:4566/_localstack/init`.

## CLI `lstk` (opcional)

Gerencia login (navegador, credenciais no keyring) e o ciclo de vida do contêiner: `lstk start`, `lstk status`, `lstk logs`, `lstk doctor`. Instalação: `brew install localstack/tap/lstk` ou `npm install -g @localstack/lstk`. Com `lstk`, a variável de ambiente não é necessária; em compose e CI, use `LOCALSTACK_AUTH_TOKEN`.

## Clientes

- Endpoint `http://localhost:4566` (ou `http://localstack:4566` dentro da rede do compose), credenciais fictícias (`AWS_ACCESS_KEY_ID=test`, `AWS_SECRET_ACCESS_KEY=test`), região fixa.
- S3: use path-style quando o nome do host não resolver subdomínios de bucket.
- Spring Cloud AWS: `spring.cloud.aws.endpoint` só no perfil local. AWS SDK v2 (Java): `endpointOverride` ou `AWS_ENDPOINT_URL` só no perfil local. Terraform: bloco `endpoints` no provider apenas na configuração local.

## Testcontainers (Java)

- Testcontainers 2.x: `org.testcontainers:testcontainers-localstack` 2.0.5. Na linha 1.x: `org.testcontainers:localstack` 1.21.4. A página de integração do LocalStack mostra uma versão 1.x antiga: confira o Maven Central.
- Passe o token: `.withEnv("LOCALSTACK_AUTH_TOKEN", System.getenv("LOCALSTACK_AUTH_TOKEN"))` e use a mesma tag fixa do compose.

## Limites

- Emulador não é a AWS: cotas, throttling, falhas regionais e latência não devem ser presumidos como reproduzidos.
- Sem `ENFORCE_IAM=1`, qualquer chamada é aceita: política permissiva passa localmente e falha na nuvem. Mesmo com avaliação de IAM, valide permissões em conta AWS de desenvolvimento.
- Snapshots de persistência podem não ser compatíveis entre versões do LocalStack: ao atualizar a tag, planeje recriar o estado.
- Tag antiga continua rodando, mas sem atualizações de segurança: atualize periodicamente.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Instalação e imagem | https://docs.localstack.cloud/aws/getting-started/installation/ |
| Token (Developer e CI) | https://docs.localstack.cloud/aws/getting-started/auth-token/ |
| Planos e recursos por plano | https://docs.localstack.cloud/aws/licensing/ |
| CI | https://docs.localstack.cloud/aws/getting-started/ci-cd/ |
| Initialization hooks | https://docs.localstack.cloud/aws/capabilities/config/initialization-hooks/ |
| Persistência | https://docs.localstack.cloud/aws/capabilities/state-management/persistence/ |
| Cloud Pods | https://docs.localstack.cloud/aws/capabilities/state-management/cloud-pods/ |
| IAM | https://docs.localstack.cloud/aws/capabilities/security-testing/iam-policy-enforcement/ |
| Serviços cobertos | https://docs.localstack.cloud/aws/services/ |
| Testcontainers | https://docs.localstack.cloud/aws/integrations/testing/testcontainers/ |
| Comportamento real do serviço | Developer Guide do serviço em https://docs.aws.amazon.com/ |
