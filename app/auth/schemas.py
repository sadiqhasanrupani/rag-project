"""Auth request/response models. `Token`/`UserOut` cross the wire; `TokenPayload`
is the decoded JWT claim shape, kept separate so callers can't confuse the two.
"""
from __future__ import annotations

from pydantic import BaseModel, ConfigDict

from app.core.roles import Role


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenPayload(BaseModel):
    sub: str
    role: Role
    exp: int


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    username: str
    role: Role
