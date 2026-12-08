"""
@file     libs/accounts/services/flow_value_service.py
@module   Session and credentials
@description
  Holds the short value that carries a person from the link check to the next step.
  In plain words: after a link is accepted the person gets a short-lived value; only its hash is a key in the cache, and the value ends when the step is done.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/flow_value_service.py
@lld-synced v0.1
@status   built
@story    US-LGN01-007
@subtask  ST-LGN01-007-BE-05
@contract C-LGN01-06, C-LGN01-07, C-LGN01-08, C-LGN01-09
@owasp   A07 AC-SEC-LGN-01-07
"""
import hashlib
import json
import re
import uuid

from libs.cache import CacheStorePort
from libs.common import SecureTokenService

FLOW_TTL_SECONDS = 900  # WV: 15 minutes
FLOW_FORM = re.compile(r"[A-Za-z0-9_-]{43,200}\Z", re.ASCII)
FLOW_KEY = "flow:"
SECRET_KEY = "flowsecret:"


def _key(prefix: str, value: str) -> str:
    return prefix + hashlib.sha256(value.encode("utf-8")).hexdigest()


class FlowValueService:
    """
    @class FlowValueService
    @story US-LGN01-007
    @subtask ST-LGN01-007-BE-05
    @contract C-LGN01-06, C-LGN01-07, C-LGN01-08, C-LGN01-09
    @owasp A07 AC-SEC-LGN-01-07
    In plain words: `issue` makes the value, `read` says who and what it is for, `end` stops it, `hold_pending_secret` keeps a not yet confirmed
    app secret beside it. Everything lives in the cache for 15 minutes; the cache key is the hash of the value, never the value.
    @dependencies CacheStorePort, SecureTokenService
    Class RTM: US-LGN01-007 | ST-LGN01-007-BE-05 | C-LGN01-06, C-LGN01-07, C-LGN01-08, C-LGN01-09 | A07 AC-SEC-LGN-01-07
    """

    def __init__(self, store: CacheStorePort, tokens: SecureTokenService, ttl: int = FLOW_TTL_SECONDS) -> None:
        self._store, self._tokens, self._ttl = store, tokens, ttl

    def issue(self, link_id: uuid.UUID, user_id: uuid.UUID, purpose: str) -> str:
        """
        @method FlowValueService.issue
        @story US-LGN01-007
        Makes a new random value for the accepted link and keeps who, which link and what for.
        """
        value = self._tokens.new_token()
        record = {"link": str(link_id), "user": str(user_id), "purpose": purpose}
        self._store.set(_key(FLOW_KEY, value), json.dumps(record), self._ttl)
        return value

    def read(self, value: object) -> dict | None:
        """
        @method FlowValueService.read
        @story US-LGN01-007
        The record of a live value; a value of another form, an unknown or an ended one gives None.
        """
        if not isinstance(value, str) or FLOW_FORM.match(value) is None:
            return None
        raw = self._store.get(_key(FLOW_KEY, value))
        return json.loads(raw) if raw else None

    def mark_password_set(self, value: object) -> bool:
        """
        @method FlowValueService.mark_password_set
        @story US-LGN01-008
        Notes in the live record that the password step is done, so the app step may follow; the life of the value starts again. False when the value is not live.
        """
        record = self.read(value)
        if record is None:
            return False
        self._store.set(_key(FLOW_KEY, str(value)), json.dumps({**record, "password_set": True}), self._ttl)
        return True

    def end(self, value: object) -> None:
        """
        @method FlowValueService.end
        @story US-LGN01-007
        Stops the value and the secret held with it.
        """
        if isinstance(value, str) and FLOW_FORM.match(value) is not None:
            self._store.delete(_key(FLOW_KEY, value))
            self._store.delete(_key(SECRET_KEY, value))

    def hold_pending_secret(self, value: object, secret: str) -> bool:
        """
        @method FlowValueService.hold_pending_secret
        @story US-LGN01-009
        Keeps the app secret until the first code confirms it. False when the value is not live (nothing is kept).
        """
        if self.read(value) is None:
            return False
        self._store.set(_key(SECRET_KEY, str(value)), secret, self._ttl)
        return True

    def pending_secret(self, value: object) -> str | None:
        """
        @method FlowValueService.pending_secret
        @story US-LGN01-009
        The held secret of a live value, else None.
        """
        return self._store.get(_key(SECRET_KEY, value)) if self.read(value) is not None else None
