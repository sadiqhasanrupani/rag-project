"""User store + password hashing + JWT issuance/verification.

The user store is an in-memory dict (starter-repo scope, Day 1). Swap for a
real table later without touching callers — they only see `get_user` /
`authenticate_user`.
"""
from __future__ import annotations

import secrets
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone

import jwt
from pwdlib import PasswordHash
from pydantic import ValidationError

from app.auth.schemas import TokenPayload
from app.core.config import settings
from app.core.roles import Role

password_hash = PasswordHash.recommended()


@dataclass(frozen=True)
class UserRecord:
    username: str
    hashed_password: str
    role: Role


def _hash(password: str) -> str:
    return password_hash.hash(password)


# TODO (optional): swap this in-memory dict for a real store (SQLite/Postgres
#   via SQLModel, or MongoDB via Motor/PyMongo) — only get_user/authenticate_user
#   below need to change; JWT issuance and RBAC logic are unaffected.
# Dummy user database (ported from the ds-rpc-01 starter's `main.py`, now
# with hashed passwords and role as the `Role` enum instead of a bare string).
_USERS_DB: dict[str, UserRecord] = {
    "Tony": UserRecord("Tony", _hash("password123"), Role.ENGINEERING),
    "Bruce": UserRecord("Bruce", _hash("securepass"), Role.MARKETING),
    "Sam": UserRecord("Sam", _hash("financepass"), Role.FINANCE),
    "Peter": UserRecord("Peter", _hash("pete123"), Role.ENGINEERING),
    "Sid": UserRecord("Sid", _hash("sidpass123"), Role.MARKETING),
    "Natasha": UserRecord("Natasha", _hash("hrpass123"), Role.HR),
}


# Verified once against an unknown username, so a lookup miss still pays the
# same argon2 cost as a real wrong-password attempt — otherwise username
# enumeration is a dict-lookup timing difference away.
_DUMMY_HASH = password_hash.hash(secrets.token_urlsafe(32))


def get_user(username: str) -> UserRecord | None:
    return _USERS_DB.get(username)


def authenticate_user(username: str, password: str) -> UserRecord | None:
    user = get_user(username)
    if user is None:
        password_hash.verify(password, _DUMMY_HASH)
        return None
    if not password_hash.verify(password, user.hashed_password):
        return None
    return user


def create_access_token(user: UserRecord) -> str:
    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.access_token_ttl_min)
    payload = {"sub": user.username, "role": user.role.value, "exp": expire}
    return jwt.encode(payload, settings.jwt_secret.get_secret_value(), algorithm=settings.jwt_algorithm)


def decode_access_token(token: str) -> TokenPayload:
    # Explicit `algorithms` allowlist — required, prevents the `alg: none` /
    # HS-vs-RS confusion attack.
    raw = jwt.decode(
        token,
        settings.jwt_secret.get_secret_value(),
        algorithms=[settings.jwt_algorithm],
    )
    try:
        return TokenPayload.model_validate(raw)
    except ValidationError as exc:
        # A validly-signed token with a missing/malformed claim (stale
        # format, hand-crafted, minted by another service) is still an
        # invalid token from this API's point of view — one exception
        # family (jwt.PyJWTError) for callers to catch, not two.
        raise jwt.InvalidTokenError(f"malformed token payload: {exc}") from exc
