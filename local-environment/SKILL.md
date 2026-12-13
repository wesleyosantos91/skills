---
name: local-environment
description: >-
  Independente de stack; referência para emulação de AWS com LocalStack.
  Monta e revisa o ambiente local de desenvolvimento com Docker Compose: serviços
  de apoio (banco, broker, cache, emuladores de nuvem) com imagens fixadas,
  healthchecks, dados iniciais, variáveis de ambiente sem segredos reais,
  diagnóstico de setup e paridade com produção. Use ao configurar ou consertar
  ambiente local, subir dependências para testes ou emular serviços AWS com
  LocalStack. Não use para imagens de produção nem para infraestrutura em nuvem.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Local Environment

## Objetivo

Qualquer pessoa sobe as dependências do projeto com um comando, num estado conhecido, sem tocar em ambientes compartilhados nem expor segredos reais.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| Dependências da aplicação (banco, broker, cache, serviços de nuvem) e versões de produção | Descubra pela configuração da aplicação; pergunte as versões de produção |
| Compose ou scripts de setup existentes | Crie `compose.yaml` na raiz ou em `infra/local` |
| Plano e token do LocalStack (Developer Token local, CI Auth Token na CI) | Pergunte; uso comercial exige plano pago |

## Fluxo de execução

1. **Serviços:** um serviço por dependência, com a **mesma versão de produção** e imagem com tag fixa (nunca `latest`).
2. **Portas:** publicadas só em `127.0.0.1`; sem conflito com serviços comuns da máquina (documente as portas).
3. **Saúde:** `healthcheck` em cada serviço e `depends_on: condition: service_healthy` entre eles.
4. **Dados iniciais:** scripts de inicialização idempotentes (criação de filas, tópicos, buckets, schema), versionados.
5. **Configuração:** `.env.example` versionado com valores fictícios; `.env` real fora do Git; aplicação falha ao subir se faltar variável obrigatória.
6. **Volumes:** nomeados e por projeto; comando documentado para reset (`docker compose down -v`) avisando que apaga dados locais.
7. **Diagnóstico:** script ou seção do README que confere Docker, versões, portas livres e saúde dos serviços, reportando o que falta sem alterar a máquina.
8. **Verificação:** `docker compose up -d --wait` sobe tudo saudável; a aplicação conecta; os testes de integração passam.

## Regras de decisão

- Para testes automatizados, prefira contêineres efêmeros (Testcontainers) ao compose compartilhado de desenvolvimento.
- Montar `/var/run/docker.sock` dá controle total do Docker do host: só quando o serviço exige (por exemplo, LocalStack criando contêineres para Lambda) e com confirmação do usuário.
- AWS local só com LocalStack, imagem `localstack/localstack` em tag fixa e `LOCALSTACK_AUTH_TOKEN` obrigatório.
- Emulador de nuvem não é a nuvem: comportamento, limites e IAM diferem; valide em ambiente real antes de produção.
- Perfil de compose (`profiles`) para serviços opcionais, mantendo o padrão leve.

## Restrições

- Não use credenciais reais de nuvem no ambiente local; endpoints locais com credenciais fictícias.
- Não versione o token do LocalStack; ele vem do `.env` local ou de segredo da CI.
- Não reutilize bancos ou volumes de outros projetos; não apague volumes sem confirmação.
- Não instale software na máquina do usuário sem autorização; o diagnóstico só informa.

## Contrato de saída

`compose.yaml`, scripts de inicialização, `.env.example`, instruções de subida, reset e diagnóstico, e o resultado da verificação (serviços saudáveis, aplicação conectada).

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/localstack.md` | Emular SQS, SNS, S3, DynamoDB ou outros serviços AWS com LocalStack: token, planos, compose, init, Testcontainers |
| `references/compose-example.md` | Montar o compose com banco, Kafka e healthchecks |
