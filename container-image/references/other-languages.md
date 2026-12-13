# Imagens Go, Python e Node

Versões dos exemplos conferidas em 12/12/2026 (Go 1.27, Python 3.15, Node 26 LTS, uv 0.13, distroless Debian 13). Use a versão do projeto e confira o suporte em https://go.dev/doc/devel/release, https://devguide.python.org/versions/ e https://nodejs.org/en/about/previous-releases.

## Go (binário estático)

```dockerfile
FROM golang:1.27-alpine AS build
WORKDIR /src
COPY go.mod go.sum ./
RUN --mount=type=cache,target=/go/pkg/mod go mod download
COPY . .
RUN --mount=type=cache,target=/go/pkg/mod --mount=type=cache,target=/root/.cache/go-build \
    CGO_ENABLED=0 go build -trimpath -ldflags="-s -w" -o /out/server ./cmd/server

FROM gcr.io/distroless/static-debian13:nonroot
COPY --from=build /out/server /server
EXPOSE 8080
ENTRYPOINT ["/server"]
```

`distroless/static` já traz certificados CA e usuário `nonroot`; com `scratch`, copie os certificados e defina `USER`.

## Python

```dockerfile
FROM python:3.15-slim AS build
WORKDIR /app
COPY --from=ghcr.io/astral-sh/uv:0.13 /uv /usr/local/bin/uv
COPY pyproject.toml uv.lock ./
RUN --mount=type=cache,target=/root/.cache/uv uv sync --frozen --no-dev --no-install-project
COPY src ./src
RUN --mount=type=cache,target=/root/.cache/uv uv sync --frozen --no-dev

FROM python:3.15-slim
WORKDIR /app
RUN useradd --uid 10001 --no-create-home app
COPY --from=build --chown=10001:10001 /app /app
ENV PATH="/app/.venv/bin:$PATH" PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
USER 10001
EXPOSE 8080
ENTRYPOINT ["python", "-m", "src.main"]
```

O virtualenv aponta para o interpretador da imagem de build: use a **mesma** imagem base (e o mesmo caminho do Python) no runtime. Copiar a `.venv` para uma imagem com outro Python (por exemplo, distroless) quebra os links do interpretador.

## Node

```dockerfile
FROM node:26-alpine AS build
WORKDIR /app
COPY package.json package-lock.json ./
RUN --mount=type=cache,target=/root/.npm npm ci
COPY . .
RUN npm run build && npm prune --omit=dev

FROM node:26-alpine
WORKDIR /app
ENV NODE_ENV=production
COPY --from=build --chown=node:node /app/dist ./dist
COPY --from=build --chown=node:node /app/node_modules ./node_modules
COPY --from=build --chown=node:node /app/package.json ./
USER node
EXPOSE 3000
CMD ["node", "dist/index.js"]
```

`npm prune --omit=dev` remove as dependências de desenvolvimento antes de copiar `node_modules` para o runtime.

## `.dockerignore` comum

```text
.git
.env
*.env
target/
build/
node_modules/
__pycache__/
.venv/
*.log
```
