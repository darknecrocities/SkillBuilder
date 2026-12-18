---
name: security
description: OWASP Top 10, secret hygiene, SQL parameterization, SSRF/BOLA defense, rate limits, and indirect prompt-injection guards.
---

# Security Hardening & Vulnerability Defense (`/security`)

> **Philosophy**: *Assume breach. Defense in depth. Never trust client input. Never interpolate variables into queries or shell commands. Never swallow errors silently. Refresh tokens must rotate with family reuse detection. All object access must be scoped to the tenant. Block private subnets on outbound requests.*

This skill establishes defensive security standards across web applications, APIs, databases, container environments, and secret management lifecycles.

---

## 1. The Five Core Security Gates

```mermaid
flowchart TD
    A["Untrusted Client Request"] --> B["Gate 1: Boundary Ingress & DDoS Defense"]
    B --> C["Gate 2: Authentication & Cryptographic Token Vault"]
    C --> D["Gate 3: Authorization & BOLA / IDOR Tenant Scoping"]
    D --> E["Gate 4: Injection & Memory Safety (SQL, Shell, ReDoS)"]
    E --> F["Gate 5: Defensive Error Handling & Audited Telemetry"]
```

1. **Gate 1: Boundary Ingress & DDoS Defense**: Cap request payloads (100KB JSON), enforce connection timeouts (3s / 15s), and throttle traffic with sliding-window / token-bucket rate limits.
2. **Gate 2: Authentication & Token Vault**: Enforce Argon2id password hashing, refresh token family rotation with reuse detection, and constant-time string comparisons.
3. **Gate 3: Authorization & BOLA Scoping**: Every database lookup and mutation MUST include the authenticated `tenant_id` / `user_id` in the `WHERE` clause.
4. **Gate 4: Injection & Memory Safety**: Strictly parameterize all SQL queries, invoke CLI processes using argument arrays (`shell=False`), and eliminate catastrophic backtracking regexes.
5. **Gate 5: Defensive Error Handling**: Prohibit silent error swallowing (`catch (e) {}`). Sanitize internal errors into RFC 7807 Problem Details with unique correlation IDs.

---

## 2. Defensive Error Handling & Fault Isolation

```typescript
// ❌ VULNERABLE: Silent catch swallows error, blinds telemetry, hides failure
try {
  await db.transaction(async (tx) => { ... });
} catch (e) {
  // Silent swallow - system now in corrupt unobserved state!
}

// ❌ VULNERABLE: Leaking internal stack trace and database topology to client
app.use((err, req, res, next) => {
  res.status(500).json({ error: err.message, stack: err.stack });
});

// ✅ DEFENSIVE: Structured RFC 7807 response with sanitized production payload
app.use(createSafeErrorHandler({
  serviceBaseUrl: "https://errors.skillbuilder.io",
  isProduction: process.env.NODE_ENV === "production"
}));
```

- **RFC 7807 Compliance**: Always return `application/problem+json` containing `type`, `title`, `status`, `detail`, `instance`, and `correlationId`.
- **Fault Domains**: Isolate third-party service failures with circuit breakers and fallback defaults.

---

## 3. Authentication & Token Vault Standards

### 3.1 Refresh Token Family Rotation
Never issue static refresh tokens. Track tokens by `family_id`. When a refresh token is exchanged:
1. Mark the presented token as used and issue a new token in the same family.
2. If an already-used token is received, **token reuse is detected**: revoke all tokens in the entire family immediately.

### 3.2 Constant-Time Equality (Mitigating Timing Attacks)
```typescript
import crypto from "node:crypto";

// ✅ DEFENSIVE: Constant-time comparison
export function secureCompare(a: string, b: string): boolean {
  const bufA = Buffer.from(a, "utf8");
  const bufB = Buffer.from(b, "utf8");
  if (bufA.length !== bufB.length) {
    crypto.timingSafeEqual(bufA, bufA);
    return false;
  }
  return crypto.timingSafeEqual(bufA, bufB);
}
```

### 3.3 Cryptographic Standards & Cookies
- **Passwords**: Hash with **Argon2id** (memory cost 64MB, 3 iterations, 4 parallelism) or **bcrypt** with work factor $\ge 12$.
- **Cookie Security**: All authentication cookies must specify `Secure; HttpOnly; SameSite=Lax; Path=/`.

---

## Extended Reference (Progressive Disclosure — Tier 3)
- Full checklists, schemas, and deep examples live in [references/extended-guide.md](references/extended-guide.md) (load on demand).
- 2026 standard: [references/agentic-prompt-injection.md](references/agentic-prompt-injection.md)
