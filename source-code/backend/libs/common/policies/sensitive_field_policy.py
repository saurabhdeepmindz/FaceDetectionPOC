"""
@file     libs/common/policies/sensitive_field_policy.py
@module   Logging and masking
@description
  Sensitive fields masked or left out of replies and log lines.
  In plain words: knows which field names are secret and replaces or removes their values, at any depth.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/policies/sensitive_field_policy.py
@lld-synced v0.1
@status   built
@story    US-SEC01-017
@subtask  ST-SEC01-017-BE-01
"""
import re
from collections.abc import Mapping
from typing import Any

MASK = "***"
MAX_DEPTH = 20
SENSITIVE_FIELDS = frozenset({
    "face_template", "template", "embedding", "embeddings", "vector", "image", "image_base64", "photo",
    "api_key", "api_key_secret", "key_secret", "secret", "client_secret",
    "password", "new_password", "old_password", "password_hash", "hash",
    "mfa_secret", "totp_secret", "second_factor_secret", "otp", "otp_code", "recovery_code",
    "session", "session_id", "session_token", "access", "access_token", "refresh", "refresh_token",
    "access_hash", "refresh_hash", "previous_refresh_hash", "token", "reset_token", "authorization",
    "cookie", "set_cookie", "x_api_key",
})
SENSITIVE_PARTS = ("password", "secret", "token", "template", "embedding", "authorization", "api_key", "_hash")
PLAIN_FIELDS = frozenset({"template_version"})  # a counter, not a template; allowed although the name holds "template"
EMPLOYEE_ID_KEYS = frozenset({"employee_id", "employee_code"})
EMPLOYEE_NAME_KEYS = frozenset({"name", "employee_name", "full_name", "first_name", "last_name"})


def _normal(name: Any) -> str:
    return re.sub(r"[^a-z0-9]+", "_", str(name).strip().lower()).strip("_")


class SensitiveFieldPolicy:
    """
    @class SensitiveFieldPolicy
    @story US-SEC01-017
    @subtask ST-SEC01-017-BE-01
    @owasp A02 AC-SEC-PLT-09
    In plain words: (drop or mask, nested).
    @dependencies none
    Class RTM: US-SEC01-017 | ST-SEC01-017-BE-01 | no contract | A02 AC-SEC-PLT-09
    """

    SENSITIVE_FIELDS = SENSITIVE_FIELDS

    def is_sensitive(self, name: Any) -> bool:
        """
        @method SensitiveFieldPolicy.is_sensitive
        @story US-SEC01-017
        True for a field name on the list or containing a secret-looking part (case and separators ignored).
        """
        key = _normal(name)
        if key in PLAIN_FIELDS:
            return False
        return key in SENSITIVE_FIELDS or any(part in key for part in SENSITIVE_PARTS)

    def mask(self, value: Any) -> str:
        """
        @method SensitiveFieldPolicy.mask
        @story US-SEC01-017
        Returns a fixed mask; nothing of the value (not even its length) is kept.
        """
        return MASK

    def strip(self, mapping: Any, drop: bool = False) -> Any:
        """
        @method SensitiveFieldPolicy.strip
        @story US-SEC01-017
        Returns a copy where every sensitive field, at any depth, is masked (log lines) or dropped (replies).
        """
        return self._walk(mapping, drop, 0)

    def _walk(self, value: Any, drop: bool, depth: int) -> Any:
        if depth > MAX_DEPTH:
            return MASK
        if isinstance(value, Mapping):
            return self._walk_mapping(value, drop, depth)
        if isinstance(value, (list, tuple, set, frozenset)):
            return [self._walk(item, drop, depth + 1) for item in value]
        return value

    def _walk_mapping(self, value: Mapping, drop: bool, depth: int) -> dict:
        keys = {_normal(k) for k in value}
        paired = bool(keys & EMPLOYEE_ID_KEYS) and bool(keys & EMPLOYEE_NAME_KEYS)
        out: dict = {}
        for key, item in value.items():
            if self.is_sensitive(key) or (paired and _normal(key) in EMPLOYEE_ID_KEYS | EMPLOYEE_NAME_KEYS):
                if not drop:
                    out[key] = MASK
            else:
                out[key] = self._walk(item, drop, depth + 1)
        return out
