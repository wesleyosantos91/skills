# Autenticação e autorização

## Fluxos OAuth 2.0 / OIDC

| Fluxo | Quando usar |
| --- | --- |
| Authorization Code + PKCE | SPA, mobile, web com backend |
| Client Credentials | Serviço a serviço (M2M) |
| Device Authorization | CLI, TV, dispositivos sem navegador |

Não use Implicit nem Resource Owner Password Credentials (desaconselhados pelo OAuth 2.0 Security BCP, RFC 9700: https://www.rfc-editor.org/rfc/rfc9700).

## Validação de JWT

- Valide assinatura com chave do emissor (JWKS), algoritmo explícito (nunca aceite `none` nem troca de algoritmo), `iss`, `aud`, `exp` e `nbf`.
- Tempo de vida curto para access tokens; refresh tokens com rotação.
- Não coloque dados sensíveis no payload: JWT é assinado, não cifrado.

Spring Security (resource server):

```java
@Bean
SecurityFilterChain api(HttpSecurity http) throws Exception {
    return http
        .authorizeHttpRequests(auth -> auth
            .requestMatchers("/actuator/health").permitAll()
            .requestMatchers("/api/admin/**").hasRole("ADMIN")
            .requestMatchers("/api/**").authenticated()
            .anyRequest().denyAll())
        .oauth2ResourceServer(oauth2 -> oauth2.jwt(Customizer.withDefaults()))
        .sessionManagement(s -> s.sessionCreationPolicy(SessionCreationPolicy.STATELESS))
        .build();
}
```

Desabilitar CSRF só é aceitável em API stateless autenticada por token no header (não por cookie).

Python: prefira `PyJWT` ou `authlib`, mantidas ativamente.

## Chaves de API

- Guarde só o **hash** da chave (por exemplo, SHA-256 com identificador da chave), nunca o texto.
- Compare em tempo constante (`MessageDigest.isEqual` em Java, `hmac.compare_digest` em Python), depois de localizar a chave pelo identificador.
- Rotação, expiração, rate limiting por chave e log de uso (sem a chave).

## Autorização

| Modelo | Quando | Exemplo |
| --- | --- | --- |
| RBAC | Permissões fixas por papel | ADMIN, MANAGER, USER |
| ABAC / por recurso | Depende do recurso ou do contexto | Dono do pedido, mesmo departamento |

- Verifique a permissão no servidor, para o recurso específico (evita IDOR). Em Spring: `@PreAuthorize` com expressão sobre o recurso, ou verificação no serviço.
- Recurso de outro usuário: responda **404** quando a existência do recurso não deve vazar, ou **403** quando a existência é pública; nunca 500.
- Teste negativo obrigatório: usuário A tentando ler, alterar e apagar recurso de B.

## Sessões e CORS

- Cookies de sessão com `Secure`, `HttpOnly` e `SameSite` adequado.
- CORS com lista explícita de origens; nunca `*` com credenciais.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Boas práticas atuais de OAuth 2.0 | RFC 9700 (Security BCP): https://www.rfc-editor.org/rfc/rfc9700 |
| PKCE | RFC 7636: https://www.rfc-editor.org/rfc/rfc7636 |
| JWT e boas práticas | RFC 7519 e RFC 8725 (JWT BCP): https://www.rfc-editor.org/rfc/rfc8725 |
| OpenID Connect | https://openid.net/specs/openid-connect-core-1_0.html |
| Senhas, sessão, autenticação | OWASP Cheat Sheet Series: https://cheatsheetseries.owasp.org/ |
| Spring Security (resource server, métodos) | https://docs.spring.io/spring-security/reference/ |
