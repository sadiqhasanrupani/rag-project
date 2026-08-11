"""`get_current_user` — the single RBAC entry point every protected route depends on."""
from __future__ import annotations

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer

from app.auth.schemas import UserOut
from app.auth.service import decode_access_token, get_user

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token")


def _credentials_error() -> HTTPException:
    # Built fresh per call — a shared module-level instance would have its
    # __cause__ mutated by `raise ... from exc` and leak one request's
    # exception chain into another's traceback under concurrency.
    return HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )


def get_current_user(token: str = Depends(oauth2_scheme)) -> UserOut:
    try:
        payload = decode_access_token(token)
    except jwt.PyJWTError as exc:
        raise _credentials_error() from exc

    # Re-read the role from the user store, not just the token claim, so a
    # role change or account removal takes effect immediately without
    # waiting for the token to expire.
    user = get_user(payload.sub)
    if user is None:
        raise _credentials_error()

    return UserOut(username=user.username, role=user.role)
