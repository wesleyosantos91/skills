# Compose de desenvolvimento

Documentação oficial: Compose (https://docs.docker.com/reference/compose-file/), healthcheck e `depends_on` (https://docs.docker.com/compose/how-tos/startup-order/).

```yaml
name: orders-local

services:
  postgres:
    image: postgres:18.7
    ports:
      - "127.0.0.1:5433:5432"
    environment:
      POSTGRES_DB: orders
      POSTGRES_USER: orders
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:?defina no .env}
    volumes:
      - postgres-data:/var/lib/postgresql   # PostgreSQL 18+: VOLUME mudou (veja abaixo)
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U orders -d orders"]
      interval: 5s
      retries: 20

  kafka:
    image: apache/kafka:4.4.0
    ports:
      - "127.0.0.1:9092:9092"
    environment:
      KAFKA_NODE_ID: 1
      KAFKA_PROCESS_ROLES: broker,controller
      KAFKA_LISTENERS: PLAINTEXT://:29092,CONTROLLER://:9093,EXTERNAL://:9092
      KAFKA_ADVERTISED_LISTENERS: PLAINTEXT://kafka:29092,EXTERNAL://localhost:9092
      KAFKA_LISTENER_SECURITY_PROTOCOL_MAP: PLAINTEXT:PLAINTEXT,CONTROLLER:PLAINTEXT,EXTERNAL:PLAINTEXT
      KAFKA_CONTROLLER_LISTENER_NAMES: CONTROLLER
      KAFKA_CONTROLLER_QUORUM_VOTERS: 1@kafka:9093
      KAFKA_OFFSETS_TOPIC_REPLICATION_FACTOR: 1
      KAFKA_TRANSACTION_STATE_LOG_REPLICATION_FACTOR: 1   # necessário para transações com um broker
      KAFKA_TRANSACTION_STATE_LOG_MIN_ISR: 1
    healthcheck:
      test: ["CMD-SHELL", "/opt/kafka/bin/kafka-topics.sh --bootstrap-server localhost:9092 --list"]
      interval: 10s
      retries: 20

  app:
    profiles: ["app"]           # opcional: normalmente a aplicação roda na IDE
    build: .
    env_file: .env
    depends_on:
      postgres: { condition: service_healthy }
      kafka: { condition: service_healthy }

volumes:
  postgres-data:
```

- **Volume do PostgreSQL:** na imagem oficial 18+, o `VOLUME` é `/var/lib/postgresql` e o `PGDATA` é `/var/lib/postgresql/18/docker`. Montar em `/var/lib/postgresql/data` (caminho das versões 17 e anteriores) grava num volume anônimo, e os dados somem ao recriar o contêiner. Para 17 ou anterior, use `/var/lib/postgresql/data`. Fonte: https://hub.docker.com/_/postgres (seção `PGDATA`).
- `${VAR:?mensagem}` faz o compose falhar se a variável faltar, em vez de subir com valor vazio.
- Porta do host diferente da padrão (5433) evita conflito com um PostgreSQL já instalado.
- `docker compose up -d --wait` espera os healthchecks; `docker compose --profile app up` inclui a aplicação.
- Versões das imagens iguais às de produção; ajuste os exemplos acima (versões conferidas em 12/12/2026: PostgreSQL 18.7, Kafka 4.4.0).

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Sintaxe do compose (`healthcheck`, `depends_on`, `profiles`, interpolação) | https://docs.docker.com/reference/compose-file/ |
| Variáveis e volumes de cada imagem oficial | Página da imagem no Docker Hub (por exemplo, https://hub.docker.com/_/postgres e https://hub.docker.com/r/apache/kafka) |
| Configuração do Kafka em modo KRaft | https://kafka.apache.org/documentation/#kraft |
| Testcontainers (contêineres efêmeros para teste) | https://testcontainers.com/ |
