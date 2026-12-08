"""
@file     libs/cache/services/challenge_cache_service.py
@module   Session and credentials
@description
  Holds a second-factor challenge for five minutes; taking it reads and deletes it in one step.
  In plain words: a challenge works once: the first take gets the user, every later take gets nothing.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/cache/services/challenge_cache_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-016
@subtask  ST-SEC01-016-BE-05
@owasp   A07 AC-SEC-PLT-42
"""
import re

from libs.cache.ports.cache_store_port import CacheStorePort

PREFIX = "mfa:challenge:"
MAX_TTL = 300
CHALLENGE_ID = re.compile(r"[A-Za-z0-9_-]{16,128}\Z")


class ChallengeCacheService:
    """
    @class ChallengeCacheService
    @story US-SEC01-016
    @subtask ST-SEC01-016-BE-05
    @owasp A07 AC-SEC-PLT-42
    In plain words: read and delete in one step; the store is asked once, so two requests cannot both win. A store
    that fails is an error, not a pass: no challenge, no second-factor sign-in (fail closed).
    @dependencies CacheStorePort
    Class RTM: US-SEC01-016 | ST-SEC01-016-BE-05 | no contract | A07 AC-SEC-PLT-42
    """

    def __init__(self, store: CacheStorePort) -> None:
        self._store = store

    def put(self, challenge_id: str, user_id: str, ttl: int = MAX_TTL) -> None:
        """
        @method ChallengeCacheService.put
        @story US-SEC01-016
        Stores the user id under the challenge id; the time limit is held between 1 and 300 seconds. A store
        failure is raised to the caller.
        """
        self._name(challenge_id)
        if not isinstance(user_id, str) or not user_id:
            raise ValueError("user id")
        self._store.set(PREFIX + challenge_id, user_id, max(1, min(int(ttl), MAX_TTL)))

    def take(self, challenge_id: str) -> str | None:
        """
        @method ChallengeCacheService.take
        @story US-SEC01-016
        Returns the user id and removes the challenge in one store call, or None when there is none (never
        stored, used, expired, or a malformed id). A store failure is raised.
        """
        try:
            name = self._name(challenge_id)
        except ValueError:
            return None
        return self._store.take(name)

    @staticmethod
    def _name(challenge_id: str) -> str:
        if not isinstance(challenge_id, str) or not CHALLENGE_ID.match(challenge_id):
            raise ValueError("challenge id")
        return PREFIX + challenge_id
