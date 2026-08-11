"""Role -> department scopes. The project's thesis artifact (Decision D1).

Import this ONE table in both the retriever and the RBAC tests. Adding a
department is a one-line diff here. This is what you point at in the interview.
"""
from __future__ import annotations

from enum import Enum


class Role(str, Enum):
    FINANCE = "finance"
    MARKETING = "marketing"
    HR = "hr"
    ENGINEERING = "engineering"
    EMPLOYEE = "employee"
    C_LEVEL = "c_level"


# Which departments each role may retrieve from. "general" is readable by all.
ROLE_SCOPES: dict[Role, frozenset[str]] = {
    Role.FINANCE:     frozenset({"finance", "general"}),
    Role.MARKETING:   frozenset({"marketing", "general"}),
    Role.HR:          frozenset({"hr", "general"}),
    Role.ENGINEERING: frozenset({"engineering", "general"}),
    Role.EMPLOYEE:    frozenset({"general"}),
    Role.C_LEVEL:     frozenset({"finance", "marketing", "hr", "engineering", "general"}),
}


def allowed_departments(role: Role) -> frozenset[str]:
    """Fail closed: an unknown role gets an empty scope, never everything."""
    scope = ROLE_SCOPES.get(role)
    if not scope:
        raise ValueError(f"unknown or unscoped role: {role!r}")
    return scope
