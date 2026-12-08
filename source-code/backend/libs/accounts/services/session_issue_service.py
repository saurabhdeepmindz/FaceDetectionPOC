"""
@file     libs/accounts/services/session_issue_service.py
@module   Access control
@description
  SessionIssueService: the only door that makes an administrator session after step 2.
  In plain words: a thin front over SessionService.create; the session is an opaque server-side record, not a token with data inside (DR-15); a new session ends the one it replaces.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/services/session_issue_service.py
@lld-synced v0.1
@status   built
@story    US-LGN01-002
@subtask  ST-LGN01-002-BE-05
@contract C-LGN01-02, C-LGN01-09
"""
import uuid

from libs.accounts.services.session_service import SessionService


class SessionIssueService:
    """
    @class SessionIssueService
    @story US-LGN01-002
    @subtask ST-LGN01-002-BE-05
    @contract C-LGN01-02, C-LGN01-09
    @owasp A07 AC-SEC-LGN-01-08
    In plain words: `issue_session` makes a new session for the user and ends the earlier one the browser held.
    @dependencies SessionService.create, SessionService.revoke
    Class RTM: US-LGN01-002 | ST-LGN01-002-BE-05 | C-LGN01-02, C-LGN01-09 | A07 AC-SEC-LGN-01-08
    """

    def __init__(self, sessions: SessionService) -> None:
        self._sessions = sessions

    async def issue_session(self, user_id: uuid.UUID, previous_session_id: uuid.UUID | None = None,
                            client: str | None = None) -> dict:
        """
        @method SessionIssueService.issue_session
        @story US-LGN01-002
        Returns {session_id, user_id, access, refresh}. The earlier session (if the caller names one) is ended
        first, so two live sessions never come from one sign-in. No account data goes into the values.
        """
        if not isinstance(user_id, uuid.UUID):
            raise TypeError("user_id must be a UUID")
        if previous_session_id is not None:
            await self._sessions.revoke(previous_session_id)
        return await self._sessions.create(user_id, client)
