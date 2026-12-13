---
name: terraform-module
description: >-
  Exclusiva para Terraform (e OpenTofu); referência com padrões para AWS. Cria e
  revisa módulos e configurações Terraform: estrutura, variáveis tipadas e
  validadas, outputs, versões fixadas, state remoto com lock, tags, menor
  privilégio, criptografia, segredos fora do código e plano revisado antes de
  aplicar. Use ao criar ou alterar infraestrutura como código em Terraform. Não use
  para CloudFormation, CDK ou Pulumi.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Terraform Module

## Objetivo

Infraestrutura reprodutível e revisável: cada mudança passa por `plan` lido por uma pessoa antes do `apply`, e o código não carrega segredos nem permissões amplas.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Versões de Terraform e providers do projeto | Leia `versions.tf` e `.terraform.lock.hcl`; sem eles, proponha restrições de versão |
| Backend de state e organização por ambiente | Pergunte; nunca use state local para ambiente compartilhado |
| Convenções de nome e tags | Siga as existentes; sem precedente, use `references/aws.md` |
| Permissão para `plan` e `apply` | `apply` só com autorização explícita; `plan` com credenciais de leitura quando possível |

## Estrutura de módulo

```text
modules/<nome>/
├── main.tf          # recursos
├── variables.tf     # entradas com type, description e validation
├── outputs.tf       # saídas com description
├── versions.tf      # required_version e required_providers
├── locals.tf        # nomes e tags calculados (opcional)
└── README.md        # uso, entradas e saídas
```

## Fluxo de execução

1. **Versões:** no módulo reutilizável, só versão **mínima** (`>= 6.0`) de Terraform e providers, para não travar quem consome; na configuração raiz, restrição pessimista (`~> 6.0`) e `.terraform.lock.hcl` versionado.
2. **Variáveis:** `type` e `description` sempre; `validation` para restrições; `sensitive = true` para valores sensíveis; sem default para o que muda por ambiente.
3. **Nomes e tags:** padrão em `locals`; tags comuns pelo `default_tags` do provider quando disponível.
4. **Segurança:** menor privilégio (sem `"*"` em actions e resources sem justificativa), criptografia em repouso, acesso público desligado por padrão, segredos vindos de gerenciador de segredos.
5. **Outputs:** o necessário para composição (IDs, ARNs, endpoints), com `description`; sensíveis marcados.
6. **Verificação local:** `terraform fmt -check -recursive`, `terraform validate`, `tflint` e um scanner de políticas (Checkov, Trivy config) quando o projeto usar. Módulo reutilizável tem testes `terraform test` (arquivos `*.tftest.hcl`, Terraform 1.6+) com `command = plan` para regras e validações.
7. **Plan:** gere e leia o plano; destaque destruições e substituições (`-/+`) e mudanças em IAM e rede.
8. **Apply:** só com autorização, a partir do plano revisado (`terraform apply plan.tfplan`).

## Regras de decisão

- Recurso com dados (banco, bucket, fila) usa `prevent_destroy` ou proteção nativa contra exclusão.
- Renomear recurso ou mover para módulo: bloco `moved`, não destruir e recriar.
- Importar recurso existente: bloco `import` revisado no plano.
- Tirar recurso do Terraform sem destruí-lo: bloco `removed` com `lifecycle { destroy = false }` (Terraform 1.7+), não `state rm` manual.
- Segredo nunca em variável comum: recursos efêmeros (1.10+), argumentos write-only (1.11+) ou segredo gerenciado pelo serviço (`references/aws.md`).
- Validação entre variáveis (`validation` referenciando outra variável) exige Terraform 1.9+; `check` blocks (1.5+) para asserções sobre a infraestrutura sem bloquear o apply.
- `count` para presença opcional; `for_each` com chaves estáveis para coleções (evita recriação por mudança de índice).
- Módulos públicos com versão fixada (`version` ou `?ref=` com tag).

## Restrições

- Nunca versione `.tfstate`, `.tfvars` com segredos nem chaves.
- Nunca rode `apply`, `destroy`, `state rm` ou `import` sem autorização explícita.
- Não use `-target` como prática normal; só em recuperação, registrado.

## Contrato de saída

Código do módulo, resultado de `fmt`, `validate` e linters, resumo do plano (criações, alterações, destruições) e riscos, e a confirmação de que nada foi aplicado sem autorização.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/aws.md` | Provider AWS: backend S3, tags, IAM, criptografia |

## Onde buscar

| Dúvida | Fonte oficial |
| --- | --- |
| Linguagem (blocos `moved`, `import`, `removed`, `check`, `ephemeral`, validações) | https://developer.hashicorp.com/terraform/language |
| Restrições de versão e recomendações para módulos | https://developer.hashicorp.com/terraform/language/expressions/version-constraints |
| Testes de módulo | https://developer.hashicorp.com/terraform/language/tests |
| Novidades e mudanças por versão | https://github.com/hashicorp/terraform/releases |
| OpenTofu (diferenças, criptografia de state) | https://opentofu.org/docs/ |
