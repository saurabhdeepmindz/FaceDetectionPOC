"""
@file     libs/access/services/session_authentication_service.py
@module   Access control
@description
  Access control: guards on every route, public list and refuse when a check fails.
  In plain words: Access control: guards on every route, public list and refuse when a check fails. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/access/services/session_authentication_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-001, US-SEC01-015
@subtask  ST-SEC01-001-BE-04
"""

from libs.accounts import SessionService, UserRepository
from libs.common import KIND_USER, Principal, RoleCode, UnauthorizedException


class SessionAuthenticationService:
    """
    @class SessionAuthenticationService
    @story US-SEC01-001, US-SEC01-015
    @subtask ST-SEC01-001-BE-04
    @owasp A01 AC-SEC-PLT-23
    In plain words: turns a session cookie value into the user's Principal; the role is read from the account every time.
    @dependencies Principal, SessionService.validate, SessionTimePolicy, UserRepository.get
    Class RTM: US-SEC01-001, US-SEC01-015 | ST-SEC01-001-BE-04 | no contract | A01 AC-SEC-PLT-23
    """

    def __init__(self, sessions: SessionService, users: UserRepository, tenant_open=None) -> None:
        self._sessions, self._users, self._tenant_open = sessions, users, tenant_open

    async def authenticate(self, access_token: object) -> Principal:
        """
        @method SessionAuthenticationService.authenticate
        @story US-SEC01-001, US-SEC01-015
        The session service hashes the value and refuses an unknown, ended, idle or old session. Then the account is
        read again: a missing, locked or disabled account, or a role nobody knows, is refused with the same error.
        """
        if not isinstance(access_token, str) or not access_token:
            raise UnauthorizedException("no session value")
        session = await self._sessions.validate(access_token)
        user = await self._users.get(session.user_id)
        if user is None or user.locked_at is not None or user.status != "active":
            raise UnauthorizedException("account not usable")
        if self._tenant_open is not None and user.tenant_id is not None and not await self._tenant_open(str(user.tenant_id)):
            raise UnauthorizedException("account not usable")
        tenant = None if user.tenant_id is None else str(user.tenant_id)
        return Principal(kind=KIND_USER, subject_id=str(user.id), tenant_id=tenant, role=_role(user.role_code))


def _role(value: object) -> RoleCode:
    try:
        return RoleCode(int(str(value)))
    except ValueError:
        raise UnauthorizedException("role not known") from None

