"""
@file     libs/accounts/utils/audit_field_filter_util.py
@module   Audit
@description
  AuditFieldFilter: removes secret fields from an audit detail before it is written.
  In plain words: passwords, codes, tokens, seeds and cookies never reach the audit table, however deep they sit.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/utils/audit_field_filter_util.py
@lld-synced v0.1
@status   built
@story    US-LGN01-006
@subtask  ST-LGN01-006-BE-03
@contract -
"""
import re
from typing import Any

SECRET_WORDS = frozenset({"password", "passwd", "pwd", "code", "otp", "secret", "token", "hash", "seed", "cookie",
                          "authorization", "refresh", "access", "session", "totp", "mac"})
KEEP = frozenset({"role_code"})
PARTS = re.compile(r"[^a-z0-9]+")


class AuditFieldFilter:
    """
    @class AuditFieldFilter
    @story US-LGN01-006
    @subtask ST-LGN01-006-BE-03
    @owasp A09 AC-SEC-LGN-01-16
    In plain words: `strip_secrets(details)` returns a copy without any field whose name holds a secret word.
    @dependencies none
    Class RTM: US-LGN01-006 | ST-LGN01-006-BE-03 | no contract | A09 AC-SEC-LGN-01-16
    """

    def strip_secrets(self, details: Any) -> dict[str, Any]:
        """
        @method AuditFieldFilter.strip_secrets
        @story US-LGN01-006
        A new dictionary; nested dictionaries and lists are cleaned the same way; anything that is not a dictionary gives {}.
        """
        return self._clean(details) if isinstance(details, dict) else {}

    def _clean(self, value: Any) -> Any:
        if isinstance(value, dict):
            return {k: self._clean(v) for k, v in value.items() if not self._secret(k)}
        if isinstance(value, (list, tuple)):
            return [self._clean(v) for v in value]
        return value

    @staticmethod
    def _secret(name: object) -> bool:
        low = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "_", str(name)).lower()  # camelCase becomes camel_case
        return low not in KEEP and any(part in SECRET_WORDS for part in PARTS.split(low))
