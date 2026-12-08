"""
@file     libs/accounts/policies/mfa_requirement_policy.py
@module   Session and credentials
@description
  Says which roles must give a second proof at every sign-in; the list is a setting (open point B-10).
  In plain words: Platform Super Administrator and Tenant Administrator need the authenticator app code; the list can be widened by setting.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/accounts/policies/mfa_requirement_policy.py
@lld-synced v0.1
@status   built
@story    US-SEC01-016
@subtask  ST-SEC01-016-BE-03
@owasp   A07 AC-SEC-PLT-42
"""
from config.security_settings import SecuritySettings
from libs.common import RoleCode


class MfaRequirementPolicy:
    """
    @class MfaRequirementPolicy
    @story US-SEC01-016
    @subtask ST-SEC01-016-BE-03
    @owasp A07 AC-SEC-PLT-42
    In plain words: `is_required(role)` is true for 10001 and 20001 unless the setting `mfa_required_roles` says otherwise.
    @dependencies SecuritySettings
    Class RTM: US-SEC01-016 | ST-SEC01-016-BE-03 | no contract | A07 AC-SEC-PLT-42
    """

    def __init__(self, settings: SecuritySettings | None = None) -> None:
        s = settings if settings is not None else SecuritySettings.from_environment()
        self._roles = frozenset(s.mfa_required_roles)

    def is_required(self, role: object) -> bool:
        """
        @method MfaRequirementPolicy.is_required
        @story US-SEC01-016
        True when the role needs a second proof. An unknown role, a missing role or a value that is not a role
        code is also true: a sign-in whose role cannot be told never skips the second proof.
        """
        try:
            code = int(RoleCode(int(str(role))))
        except (ValueError, TypeError):
            return True
        return code in self._roles
