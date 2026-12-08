"""
@file     libs/accounts/services/step_one_token_service.py
@module   Access control
@description
  StepOneTokenService: the one-time step-1 value between the password and the code.
  In plain words: after a right password a random id is issued (kept in an HTTP-only cookie); the server holds who it belongs to for 5 minutes; it can be used once.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/step_one_token_service.py
@lld-synced v0.1
@status   built
@story    US-LGN01-001
@subtask  ST-LGN01-001-BE-05
@contract C-LGN01-01, C-LGN01-02
"""
import re
import secrets

from libs.cache import CacheStorePort

PREFIX = "signin:step1:"
TTL_SECONDS = 300  # 5 minutes (Suggested in the LLD; to become a setting under EPIC-PLT-05)
TOKEN = re.compile(r"[A-Za-z0-9_-]{43}\Z")


class StepOneTokenService:
    """
    @class StepOneTokenService
    @story US-LGN01-001
    @subtask ST-LGN01-001-BE-05
    @contract C-LGN01-01, C-LGN01-02
    @owasp A07 AC-SEC-LGN-01-04
    In plain words: `issue(user_id)` returns a random 256-bit id and stores `user_id` under it for 5 minutes;
    `consume(token)` returns the user id and removes the value in the same store call, so two uses at once give one winner.
    @dependencies CacheStorePort
    Class RTM: US-LGN01-001 | ST-LGN01-001-BE-05 | C-LGN01-01, C-LGN01-02 | A07 AC-SEC-LGN-01-04
    """

    def __init__(self, store: CacheStorePort, ttl_seconds: int = TTL_SECONDS) -> None:
        self._store, self._ttl = store, ttl_seconds

    def issue(self, user_id: str) -> str:
        """A new one-time value bound to the account; no session exists yet. A store failure is raised."""
        if not user_id:
            raise ValueError("user id")
        token = secrets.token_urlsafe(32)
        self._store.set(PREFIX + token, user_id, self._ttl)
        return token

    def consume(self, token: object) -> str | None:
        """The user id, or None when the value is missing, malformed, used or expired. A store failure is raised."""
        if not isinstance(token, str) or TOKEN.match(token) is None:
            return None
        return self._store.take(PREFIX + token)
