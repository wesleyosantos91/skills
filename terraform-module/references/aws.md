# Terraform com AWS

Documentação oficial: provider AWS (https://registry.terraform.io/providers/hashicorp/aws/latest/docs), backend S3 (https://developer.hashicorp.com/terraform/language/backend/s3).

## Backend com lock nativo no S3

```hcl
terraform {
  required_version = ">= 1.11"
  backend "s3" {
    bucket       = "acme-terraform-state"
    key          = "orders/prod/terraform.tfstate"
    region       = "us-east-1"
    encrypt      = true
    use_lockfile = true   # lock no próprio S3 (GA no Terraform 1.11); dispensa tabela DynamoDB
  }
  required_providers {
    aws = { source = "hashicorp/aws", version = "~> 6.0" }
  }
}
```

- Bucket do state com versionamento, criptografia, bloqueio de acesso público e política restrita.
- State separado por ambiente (chave ou conta diferente).
- A tabela DynamoDB (`dynamodb_table`) continua suportada, mas está marcada como obsoleta em favor de `use_lockfile`; confirme na documentação da versão em uso.

## Tags

```hcl
provider "aws" {
  region = var.region
  default_tags {
    tags = {
      Environment = var.environment
      Service     = var.service
      ManagedBy   = "terraform"
    }
  }
}
```

## IAM com menor privilégio

```hcl
data "aws_iam_policy_document" "consumer" {
  statement {
    actions   = ["sqs:ReceiveMessage", "sqs:DeleteMessage", "sqs:GetQueueAttributes"]
    resources = [aws_sqs_queue.orders.arn]
  }
}
```

Prefira `aws_iam_policy_document` a JSON escrito à mão; ações e recursos explícitos.

## Criptografia e acesso

| Recurso | Configuração |
| --- | --- |
| S3 | `aws_s3_bucket_public_access_block` com tudo bloqueado; `aws_s3_bucket_server_side_encryption_configuration` |
| RDS | `storage_encrypted = true`, `deletion_protection = true`, `publicly_accessible = false` |
| SQS / SNS | `sqs_managed_sse_enabled = true` ou `kms_master_key_id` |
| DynamoDB | `server_side_encryption { enabled = true }`, `point_in_time_recovery { enabled = true }` |
| CloudWatch Logs | `retention_in_days` sempre definido |

## Segredos

`aws_secretsmanager_secret` com o valor gerado fora do código (ou `manage_master_user_password = true` no RDS); a aplicação lê o segredo em tempo de execução. Valor de segredo em variável fica no state: trate o state como dado sensível.

## Segredos fora do state (Terraform 1.10+)

- **Recursos efêmeros** (`ephemeral "aws_secretsmanager_secret_version" ...`, Terraform 1.10+) leem o segredo durante o plano e o apply sem gravá-lo no state nem no arquivo de plano.
- **Argumentos write-only** (Terraform 1.11+): atributos com sufixo `_wo` (por exemplo, `password_wo` com `password_wo_version` em `aws_db_instance`) recebem o valor sem persisti-lo. Confira na documentação do recurso, na versão do provider em uso, se o argumento existe.
- Sem esses recursos, prefira o segredo gerenciado pelo próprio serviço (`manage_master_user_password = true` no RDS).

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Argumentos e atributos de cada recurso AWS | https://registry.terraform.io/providers/hashicorp/aws/latest/docs (selecione a versão do provider) |
| Backend S3 e `use_lockfile` | https://developer.hashicorp.com/terraform/language/backend/s3 |
| Recursos efêmeros e write-only | https://developer.hashicorp.com/terraform/language/resources/ephemeral e https://developer.hashicorp.com/terraform/language/resources/ephemeral/write-only |
| Mudanças do provider entre versões maiores | Guia de upgrade do provider AWS no Registry (seção "Guides") |
| Políticas IAM (ações, recursos, condições) | Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/ |
