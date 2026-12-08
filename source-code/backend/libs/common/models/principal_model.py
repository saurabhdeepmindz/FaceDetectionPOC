"""
@file     libs/common/models/principal_model.py
@module   Access control
@description
  who is calling: an API key or a signed-in user, with tenant, role and key scopes.
  In plain words: who is calling: an API key or a signed-in user, with tenant, role and key scopes.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/models/principal_model.py
@lld-synced v0.1
@status   built
@story    US-SEC01-001
@subtask  ST-SEC01-001-BE-01
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from libs.common.enums.role_code_enum import RoleCode

KIND_KEY = "key"
KIND_USER = "user"


@dataclass(frozen=True)
class Principal:
    """
    @class Principal
    @story US-SEC01-001
    @subtask ST-SEC01-001-BE-01
    In plain words: the identity of the caller that a guard hands on; it cannot be changed after it is made.
    @dependencies none
    Class RTM: US-SEC01-001 | ST-SEC01-001-BE-01 | no contract
    """

    kind: str
    subject_id: str
    tenant_id: str | None = None
    role: RoleCode | int | None = None
    scopes: frozenset[str] = field(default_factory=frozenset)

    def __post_init__(self) -> None:
        if self.kind not in (KIND_KEY, KIND_USER):
            raise ValueError("unknown principal kind")

    def is_key(self) -> bool:
        """
        @method Principal.is_key
        @story US-SEC01-001
        """
        return self.kind == KIND_KEY

    def is_user(self) -> bool:
        """
        @method Principal.is_user
        @story US-SEC01-001
        """
        return self.kind == KIND_USER

    def has_scope(self, name: str) -> bool:
        """
        @method Principal.has_scope
        @story US-SEC01-001
        """
        return self.is_key() and bool(name) and name in self.scopes
