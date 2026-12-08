"""
@file     libs/accounts/services/accepted_code_service.py
@module   Access control
@description
  AcceptedCodeService: a six-digit code works once.
  In plain words: after a code is accepted it is remembered for as long as codes of its time window are valid, so the same code cannot be used again (a shoulder-surfed or replayed code).
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/accepted_code_service.py
@lld-synced v0.1
@status   built
@story    US-LGN01-002
@subtask  ST-LGN01-002-BE-04
@contract C-LGN01-02
"""
import hashlib

from libs.cache import CacheStorePort

PREFIX = "signin:code:"
WINDOW_SECONDS = 90  # a code of the current step and one step either side (3 steps of 30 seconds)


class AcceptedCodeService:
    """
    @class AcceptedCodeService
    @story US-LGN01-002
    @subtask ST-LGN01-002-BE-04
    @contract C-LGN01-02
    @owasp A07 AC-SEC-LGN-01-05
    In plain words: `was_used(user_id, code)` says whether this code was accepted for this person inside the window; `remember(user_id, code)` records it.
    `claim` does both in one atomic store call and is what the sign-in uses, so two requests with the same code at once give one winner.
    Only a short hash of the code is stored, with the user id, never the code. A store failure is raised (the sign-in then refuses).
    @dependencies CacheStorePort
    Class RTM: US-LGN01-002 | ST-LGN01-002-BE-04 | C-LGN01-02 | A07 AC-SEC-LGN-01-05
    """

    def __init__(self, store: CacheStorePort, window_seconds: int = WINDOW_SECONDS) -> None:
        self._store, self._window = store, window_seconds

    def was_used(self, user_id: str, code: str) -> bool:
        """True when the code was already accepted for this person in the window."""
        return self._store.get(self._name(user_id, code)) is not None

    def remember(self, user_id: str, code: str) -> None:
        """Record an accepted code for the length of the window."""
        self._store.set(self._name(user_id, code), "1", self._window)

    def claim(self, user_id: str, code: str) -> bool:
        """True for the first call with this code in the window (and records it), False for every later one."""
        count, _left = self._store.incr(self._name(user_id, code), self._window)
        return count == 1

    @staticmethod
    def _name(user_id: str, code: str) -> str:
        if not user_id or not isinstance(code, str) or not code:
            raise ValueError("user id and code are required")
        return PREFIX + hashlib.sha256(f"{user_id}:{code}".encode()).hexdigest()[:32]
