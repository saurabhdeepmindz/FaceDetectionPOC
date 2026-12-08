"""
@file     libs/tenants/services/limits_change_service.py
@module   Session and credentials
@description
  A saved change applies from the next request and is recorded.
  In plain words: A saved change applies from the next request and is recorded. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@lld-file docs/modules/PLT/lld/EPIC-PLT-02/LLD-EPIC-PLT-02-limits-and-features-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-02/pseudo-code/libs/tenants/services/limits_change_service.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT02-004
@subtask  ST-PLT02-004-BE-01
"""

class LimitsChangeService:
    """
    @class LimitsChangeService
    @story US-PLT02-004
    @subtask ST-PLT02-004-BE-01
    @owasp A09 AC-SEC-PLT-06-06
    @owasp A09 AC-SEC-PLT-06-06
    In plain words: A saved change applies from the next request and is recorded.
    @dependencies none
    Class RTM: US-PLT02-004 | ST-PLT02-004-BE-01 | no contract | A09 AC-SEC-PLT-06-06; A09 AC-SEC-PLT-06-06
    """

    def record_change(self):
        """
        @method LimitsChangeService.record_change
        @story US-PLT02-004
        """
        # TODO: Each change of limits or switches is recorded with who, what, when, tenant, old and new values and result; the entry cannot be changed unseen
        raise NotImplementedError

    def refresh_after_commit(self):
        """
        @method LimitsChangeService.refresh_after_commit
        @story US-PLT02-004
        """
        # TODO: Each change of limits or switches is recorded with who, what, when, tenant, old and new values and result; the entry cannot be changed unseen
        raise NotImplementedError

