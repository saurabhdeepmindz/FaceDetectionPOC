"""
@file     libs/devices/policies/pairing_code_policy.py
@module   Device registry
@description
  The one-time pairing code and the device key.
  In plain words: a pairing code is 8 letters and digits without look-alikes, shown as XXXX-XXXX, valid 15 minutes and used once; a device key is a long random secret shown once; only a hash of either is kept.
@author   Project team
@version  0.1.0
@lld      EPIC-API-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API10-003, US-API10-004
@subtask  ST-API10-003-BE-02
@contract C-API10-03, C-API10-04
@owasp   A02 A04
"""
import hashlib
import secrets

ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
CODE_LENGTH = 8
CODE_MINUTES = 15
KEY_PREFIX = "fdd_"


class PairingCodePolicy:
    """
    @class PairingCodePolicy
    @story US-API10-003, US-API10-004
    @subtask ST-API10-003-BE-02
    @contract C-API10-03, C-API10-04
    @owasp A02 A04
    In plain words: `new_code` gives a code and `show` its XXXX-XXXX form; `clean` turns what a person typed into the stored form or None; `digest` is the hash that is kept; `new_key` gives a device key (`fdd_<id>.<secret>`) and its parts.
    @dependencies none
    Class RTM: US-API10-003 | ST-API10-003-BE-02 | C-API10-03 | A02 A04
    """

    @staticmethod
    def new_code() -> str:
        return "".join(secrets.choice(ALPHABET) for _ in range(CODE_LENGTH))

    @staticmethod
    def show(code: str) -> str:
        return f"{code[:4]}-{code[4:]}"

    @staticmethod
    def clean(text: object) -> str | None:
        if not isinstance(text, str) or len(text) > 20:
            return None
        code = text.replace("-", "").replace(" ", "").upper()
        return code if len(code) == CODE_LENGTH and all(c in ALPHABET for c in code) else None

    @staticmethod
    def digest(value: str) -> str:
        return hashlib.sha256(value.encode("utf-8")).hexdigest()

    @staticmethod
    def new_key() -> tuple[str, str, str]:
        """(key_id, whole key, hash of the whole key)."""
        key_id = KEY_PREFIX + secrets.token_urlsafe(12)
        raw = f"{key_id}.{secrets.token_urlsafe(32)}"
        return key_id, raw, PairingCodePolicy.digest(raw)
