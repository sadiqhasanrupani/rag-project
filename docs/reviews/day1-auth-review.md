# Day 1 code review — FastAPI skeleton + JWT auth

Date: 2026-08-12
Scope: `app/main.py`, `app/auth/{schemas,service,dependencies,router}.py` (`app/core/config.py`, `app/core/roles.py` reviewed as context only — pre-existing from Day 0).

Reviewed by an independent agent pass against the real installed dependency versions (PyJWT 2.13.0, pydantic-settings 2.14.2), then verified by execution — not inferred from reading alone. All findings below were fixed in this same session; none were deferred.

## What Day 1 built

- `GET /health`
- `POST /auth/token` — `OAuth2PasswordRequestForm` login, issues a JWT (HS256, `exp` claim, explicit `algorithms=[...]` allowlist on decode)
- `GET /auth/me` — returns the caller's identity from `get_current_user`
- `POST /chat` — protected placeholder (real retrieval-backed chat is Day 2)
- In-memory user store (ported from the ds-rpc-01 starter's hardcoded `users_db`), passwords hashed with `pwdlib` argon2 instead of stored in plaintext
- `get_current_user` re-reads the role from the user store by username rather than trusting the token's embedded role claim, so a role change or account removal takes effect without waiting for token expiry

Out of scope for Day 1 (unchanged, intentional): rate limiting, refresh tokens, HTTPS enforcement, a real database, RBAC enforcement inside `/chat`.

## Findings and fixes

| # | Severity | Issue | File | Fix |
|---|---|---|---|---|
| 1 | High | `JWT_SECRET=` (present but blank in `.env`) satisfied pydantic's required-field check without satisfying "actually configured" — server would boot and sign every token with an empty HS256 key | `app/core/config.py` | Added a `field_validator` on `jwt_secret` that rejects blank/whitespace-only values |
| 2 | Medium-high | Username enumeration via timing: an unknown username returned in ~0.0003ms vs. ~67ms for a wrong password against a real user (~200,000x difference) | `app/auth/service.py` | `authenticate_user` now runs an argon2 verify against a fixed dummy hash on the unknown-user path too, so both paths cost the same |
| 3 | Medium | A validly-signed token missing the `role` claim raised `pydantic.ValidationError`, which isn't a `jwt.PyJWTError` subclass — propagated as an unhandled 500 instead of 401 | `app/auth/service.py`, `app/auth/dependencies.py` | `decode_access_token` now catches `ValidationError` and re-raises as `jwt.InvalidTokenError`, so `get_current_user` only needs one exception family |
| 4 | Low-medium | `_CREDENTIALS_ERROR` was a shared module-level `HTTPException` instance; `raise X from exc` mutates `X.__cause__` in place, so one request's decode exception could show up as another concurrent request's cause in logs/Sentry | `app/auth/dependencies.py` | Replaced the singleton with a `_credentials_error()` factory that builds a fresh exception per call |

## Verified correct (checked, not just assumed)

- JWT `exp` as a `datetime`: PyJWT auto-converts via `timegm(dt.utctimetuple())` on encode and returns `int` on decode — matches `TokenPayload.exp: int`.
- No password or secret is ever logged or echoed in an error.
- No role/permission is derived from client-supplied input — `TokenPayload` only ever comes from a server-signed JWT, and the role is re-derived from the store, not trusted from the token.
- Route handlers are plain `def`, not `async def` — correct, since argon2 verify and `jwt.encode`/`decode` are blocking CPU work; FastAPI runs sync routes in a threadpool instead of blocking the event loop.

## Verification run (post-fix)

```
health                                          200
POST /chat without auth                         401
POST /auth/token wrong password                 401
POST /auth/token correct password                200
GET /auth/me with valid token                    200
POST /chat with valid token                       200
JWT_SECRET="   " (blank) at Settings() init      rejected — ValueError
authenticate_user timing: unknown-user vs wrong-password   ratio 1.02 (was ~200,000x)
GET /auth/me with signed-but-missing-role token   401 (was 500)
_credentials_error() called twice                 second instance's __cause__ is None (no leak)
```

## Next (Day 2, per the project plan)

Ingestion script producing per-department FAISS indexes, role-to-index resolver, `test_rbac.py` before the UI, `/chat` working in curl.
