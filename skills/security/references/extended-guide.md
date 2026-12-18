# security — Extended Reference Guide

## 4. Application-Layer DDoS & Resource Exhaustion Defense

### 4.1 Multi-Tier Rate Limiting Matrix
- **Public Auth Endpoints** (`/auth/login`, `/auth/register`): 5–10 requests/min per IP.
- **Authenticated APIs**: 100–300 requests/min per user/tenant.
- **Quota Headers**: Emit `RateLimit-Limit`, `RateLimit-Remaining`, `RateLimit-Reset`, and `Retry-After`. Return HTTP `429 Too Many Requests`.

### 4.2 Slowloris & Request Caps
- **Connection Handshake**: 3 seconds timeout.
- **Body Reception**: 15 seconds read timeout.
- **Body Size**: Cap JSON bodies to `100kb`.
- **ReDoS Prevention**: Eliminate nested quantifiers (`(a+)+`) and verify regexes against linear execution engines.

---

## 5. OWASP Top 10 & SSRF Defense

### 5.1 Server-Side Request Forgery (SSRF)
When fetching user-provided URLs (webhooks, avatar imports):
1. Whitelist protocol schemes: strictly `http` and `https`.
2. Resolve DNS and inspect resolved IP addresses. Reject:
   - Private subnets (RFC 1918: `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`)
   - Loopback (`127.0.0.0/8`, `::1`)
   - Link-local & cloud metadata (`169.254.169.254`)
3. Pin the connection socket to the validated IP to prevent DNS rebinding attacks.

### 5.2 Broken Object Level Authorization (BOLA/IDOR)
Always scope database queries to the authenticated tenant or user:
```sql
-- ✅ Defensive tenant scoping
SELECT * FROM invoices 
WHERE id = $1 AND tenant_id = $2;
```

---

## 6. Security Hygiene Auditor CLI

Scan your repository for hardcoded secrets, unsafe shell executions, SQL interpolations, silent error swallowing, and stack leaks:

```bash
python3 skills/security/scripts/audit_security_hygiene.py --path . --strict
```

Audited Rules:
- `HARDCODED-*-KEY`: Detects exposed API keys, private keys, or tokens.
- `UNSAFE-SQL-INTERPOLATION`: Flags SQL queries built via string interpolation or f-strings.
- `UNSAFE-EVAL-EXEC` / `UNSAFE-SHELL-TRUE`: Catches dynamic code and unescaped shell commands.
- `SILENT-ERROR-SWALLOWING`: Flags empty catch blocks or `except: pass`.
- `SENSITIVE-STACK-LEAK`: Flags leaking raw exception stack traces in HTTP responses.
- `INSECURE-CORS-WILDCARD`: Flags wildcard CORS origins combined with credentials.
- `VULNERABLE-REDOS`: Detects catastrophic backtracking patterns in regexes.

---

## 7. Security Architecture References & Templates

- [`defensive-error-handling-and-resilience.md`](references/defensive-error-handling-and-resilience.md) - Error isolation & RFC 7807.
- [`auth-security-and-token-rotation.md`](references/auth-security-and-token-rotation.md) - Refresh token family rotation & constant-time compare.
- [`ddos-rate-limiting-and-resource-starvation.md`](references/ddos-rate-limiting-and-resource-starvation.md) - Rate limiting & Slowloris timeouts.
- [`owasp-top-10-and-ssrf-defense.md`](references/owasp-top-10-and-ssrf-defense.md) - SSRF post-DNS validation & CSP headers.
- **Production Templates**:
  - [`SafeErrorHandler.ts`](templates/SafeErrorHandler.ts) - RFC 7807 error middleware.
  - [`TokenBucketRateLimiter.ts`](templates/TokenBucketRateLimiter.ts) - Token bucket rate limiter.
  - [`TokenVault.ts`](templates/TokenVault.ts) - Cryptographic token vault & rotation.
  - [`ssrf_guardian.py`](templates/ssrf_guardian.py) - Outbound URL validation & IP pinning.

## 2026 Extension Reference
- See [references/agentic-prompt-injection.md](references/agentic-prompt-injection.md) for 2026 workflow guidance.
