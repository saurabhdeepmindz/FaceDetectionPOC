"""
@file     libs/accounts/utils/audit_field_filter_util.py
@module   Error handling
@description
  Sign-in, lock, reset and registration events are recorded and failed sign-ins raise an alert.
  In plain words: Sign-in, lock, reset and registration events are recorded and failed sign-ins raise an alert. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/utils/audit_field_filter_util.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-006
@subtask  ST-LGN01-006-BE-03
"""

class AuditFieldFilter:
    """
    @class AuditFieldFilter
    @story US-LGN01-006
    @subtask ST-LGN01-006-BE-03
    @owasp A09 AC-SEC-LGN-01-16
    In plain words: Sign-in, lock, reset and registration events are recorded and failed sign-ins raise an alert.
    @dependencies none
    Class RTM: US-LGN01-006 | ST-LGN01-006-BE-03 | no contract | A09 AC-SEC-LGN-01-16
    """

    def strip_secrets(self):
        """
        @method AuditFieldFilter.strip_secrets
        @story US-LGN01-006
        """
        # TODO: Secret fields are stripped before an entry is written
        raise NotImplementedError

