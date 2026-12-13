# Checklist detalhado por categoria OWASP

Verificado em 12/12/2026: OWASP Top 10:2025, OWASP API Security Top 10 (edição 2023, a mais recente) e ASVS 5.0.0 (estável, publicado em 30/05/2025). Use o ASVS como requisito verificável quando o projeto adotar um nível (L1, L2 ou L3); o Top 10 é uma lista de conscientização, não um padrão de verificação.

Carregue só as seções das áreas tocadas pela mudança.

## A01:2025 Broken Access Control (API1, API3, API5:2023)

- Toda rota nova tem regra explícita; o padrão final é negar (`denyAll`).
- **Por objeto (IDOR/BOLA):** o servidor confere se o recurso pertence ao usuário ou ao tenant em **cada** operação (ler, alterar, apagar, listar, exportar). Filtrar a lista não basta se a rota por ID não confere.
- **Por propriedade (API3):** sem mass assignment. O DTO de entrada só aceita campos editáveis pelo usuário (nunca `role`, `ownerId`, `status` de aprovação). A resposta não devolve campos internos.
- **Por função (API5):** rotas administrativas separadas e protegidas por papel; não dependa de esconder a URL.
- Multi-tenant: o tenant vem do token, nunca de parâmetro do cliente.
- Teste negativo obrigatório: usuário A contra recursos de B, papel comum contra rota de admin.

## A02:2025 Security Misconfiguration (API8)

- Endpoints de administração e diagnóstico (Actuator, consoles, Swagger UI em produção) desligados ou protegidos.
- Cabeçalhos em respostas de navegador: `Strict-Transport-Security`, `Content-Security-Policy`, `X-Content-Type-Options: nosniff`, `frame-ancestors` (ou `X-Frame-Options`).
- CORS com origens explícitas; nunca `*` com credenciais.
- Mensagens de erro genéricas; detalhe só no log.
- Padrões inseguros desligados (listagem de diretório, métodos HTTP não usados, contas padrão).

## A03:2025 Software Supply Chain Failures

- Dependência nova: necessidade justificada, mantenedor ativo, licença compatível, vulnerabilidades conhecidas checadas pela ferramenta do projeto (SCA); sem ferramenta, registre `NOT RUN`.
- Versões fixadas e lockfile versionado; imagens por tag fixa ou digest; GitHub Actions por SHA de commit.
- Repositórios de pacotes confiáveis; atenção a typosquatting e a pacotes recém-publicados.
- Build reproduzível e artefato assinado ou com proveniência, quando o projeto exigir (SLSA).
- Scripts baixados e executados no build (`curl | sh`) são achado.

## A04:2025 Cryptographic Failures

- TLS em toda comunicação externa; nunca desligue a validação de certificado (`trustAll`, `verify=False`).
- **Senhas:** Argon2id (mínimo 19 MiB de memória, 2 iterações, paralelismo 1); sem Argon2id, scrypt (N=2^17, r=8, p=1); legado, bcrypt com custo 10 ou mais (limite de 72 bytes); com exigência FIPS-140, PBKDF2-HMAC-SHA-256 com 600.000 iterações ou mais (OWASP Password Storage Cheat Sheet).
- Nada de MD5 ou SHA-1 para segurança; nada de criptografia caseira.
- Cifragem simétrica com modo autenticado (AES-GCM) e nonce único; chaves em KMS ou cofre, com rotação.
- Aleatoriedade para tokens: gerador criptográfico (`SecureRandom`, `secrets`).
- Dados sensíveis em repouso cifrados, conforme a classificação.

## A05:2025 Injection

- SQL, JPQL e NoSQL só com parâmetros; nome de coluna ou ordenação vinda do cliente passa por lista permitida.
- Sem comando de sistema montado com entrada externa; se inevitável, lista de argumentos sem shell.
- Sem expressão avaliada com entrada externa (SpEL, OGNL, template de servidor).
- Saída para navegador com escape do contexto (HTML, atributo, JS, URL); CSP como defesa adicional (XSS).
- XML com entidades externas desligadas (XXE); LDAP e cabeçalhos com escape.
- Logs: quebre ou escape CR/LF da entrada (log injection).

## A06:2025 Insecure Design (API6)

- Fluxos de negócio sensíveis (cadastro, compra, cupom, transferência) com limite por usuário, detecção de automação e regras contra abuso.
- Limites de recursos (API4): tamanho de payload, número de itens, paginação máxima, timeouts, rate limit por cliente.
- Threat model para fronteiras novas (`templates/threat-model.md`).

## A07:2025 Authentication Failures (API2)

- Fluxos OAuth e validação de JWT: `authn-authz.md`.
- Proteção contra força bruta e credential stuffing: rate limit, atraso progressivo, MFA quando aplicável.
- Mensagens de login e recuperação de senha que não revelam se a conta existe.
- Sessão renovada após login; logout invalida no servidor; tokens com expiração curta.

## A08:2025 Software or Data Integrity Failures

- Sem desserialização nativa (Java `ObjectInputStream`, `pickle`) de dado externo; JSON sem default typing polimórfico aberto.
- Atualizações, plugins e webhooks verificados (assinatura, HMAC com comparação em tempo constante).
- Pipeline de CI com permissões mínimas; segredos só em jobs que precisam deles.

## A09:2025 Security Logging and Alerting Failures

- Eventos de segurança registrados (login, falha de autorização, mudança de permissão, acesso a dado sensível), com usuário, origem e correlação, **sem** segredos nem dados pessoais desnecessários.
- Alerta para padrões suspeitos (picos de 401/403, falhas de login), não só log.

## A10:2025 Mishandling of Exceptional Conditions

- Falhas fecham o acesso (fail-closed): erro na checagem de permissão nega.
- Exceções tratadas sem vazar detalhe e sem deixar estado parcial (transação desfeita).
- Recursos liberados em erro (conexões, arquivos, locks); timeouts em toda chamada externa.

## API7:2023 Server Side Request Forgery (SSRF)

- URL fornecida pelo usuário (webhook, importação, preview) só para destinos permitidos (lista de hosts e esquemas).
- Resolva o DNS e bloqueie endereços internos, loopback, link-local (`169.254.169.254`, metadados de nuvem) e redes privadas; refaça a checagem a cada redirecionamento.
- Em AWS, exija IMDSv2 nas instâncias.

## API9 e API10:2023 Inventário e consumo de APIs de terceiros

- Versões e ambientes de API documentados; versões antigas desligadas.
- Resposta de API de terceiro é entrada não confiável: valide, limite tamanho e trate erro.

## LLM, agentes e MCP

Base: OWASP Top 10 for LLM Applications (edição 2025; a OWASP já publica a lista de 2026, confira a versão vigente).

- Prompt Injection: conteúdo externo (páginas, documentos, saídas de ferramentas) nunca vira instrução.
- Excessive Agency: ferramentas do agente com menor privilégio e confirmação humana para ações destrutivas ou externas.
- Saída do modelo tratada como entrada não confiável antes de ir para SQL, shell, HTML ou outra ferramenta.
- Dados sensíveis fora do contexto enviado ao modelo, salvo necessidade aprovada.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Requisitos verificáveis por nível | OWASP ASVS 5.0.0: https://asvs.owasp.org/ (texto no GitHub: https://github.com/OWASP/ASVS) |
| Categorias de risco | OWASP Top 10:2025: https://top10.owasp.org/2025/ |
| Riscos específicos de API | OWASP API Security Top 10 2023: https://api-security.owasp.org/ |
| Como implementar um controle | OWASP Cheat Sheet Series: https://cheatsheetseries.owasp.org/ |
| Riscos de LLM e agentes | https://genai.owasp.org/ |
| Fraquezas por identificador | MITRE CWE: https://cwe.mitre.org/ |
| Vulnerabilidade de uma dependência | NVD: https://nvd.nist.gov/ e GitHub Advisory Database: https://github.com/advisories |
| Proveniência de build | SLSA: https://slsa.dev/ |
| Spring Security | https://docs.spring.io/spring-security/reference/ |
