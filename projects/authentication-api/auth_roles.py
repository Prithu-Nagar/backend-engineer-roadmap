"""Role-based access control helpers for the Authentication API.

The MVP ships a two-role model. The helpers deliberately keep the rule table
central so that adding a role or an endpoint later is a single edit.
"""

from __future__ import annotations

from typing import Any

ROLE_ADMIN = "admin"
ROLE_USER = "user"
KNOWN_ROLES = frozenset({ROLE_ADMIN, ROLE_USER})


def has_required_role(payload: dict[str, Any], *required_roles: str) -> bool:
    """True when the token payload carries at least one of the given roles.

    An empty ``required_roles`` tuple means "any authenticated user" so the
    same helper can be used for plain auth and RBAC gating.
    """
    if not required_roles:
        return True
    role = payload.get("role", ROLE_USER)
    return role in required_roles


def admin_only(payload: dict[str, Any]) -> bool:
    return has_required_role(payload, ROLE_ADMIN)


def assign_role_to_user(user: Any, role: str) -> Any:
    """Set a user's role, rejecting anything outside the known set.

    The caller owns the session; this helper only flushes the attribute change
    so the change participates in the caller's transaction.
    """
    if role not in KNOWN_ROLES:
        raise ValueError(
            f"unknown role {role!r}; expected one of {sorted(KNOWN_ROLES)}"
        )
    user.role = role
    return user
