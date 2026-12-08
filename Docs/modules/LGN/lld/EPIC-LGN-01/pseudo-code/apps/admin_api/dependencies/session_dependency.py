"""
@file     apps/admin_api/dependencies/session_dependency.py
@module   Session and credentials
@description
  Server refuses every protected request without a session, and any check that fails.
  In plain words: Server refuses every protected request without a session, and any check that fails. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/apps/admin_api/dependencies/session_dependency.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-013
@subtask  ST-LGN01-013-BE-01
"""

class session_dependency:
    """
    @class session_dependency
    @story US-LGN01-013
    @subtask ST-LGN01-013-BE-01
    @owasp A01 AC-SEC-LGN-01-04
    @owasp A04 AC-SEC-LGN-01-19
    In plain words: Server refuses every protected request without a session, and any check that fails.
    @dependencies none
    Class RTM: US-LGN01-013 | ST-LGN01-013-BE-01 | no contract | A01 AC-SEC-LGN-01-04; A04 AC-SEC-LGN-01-19
    """

    def require_session(self):
        """
        @method session_dependency.require_session
        @story US-LGN01-013
        """
        # TODO: step 1: A route on the written list passes without a session; every other route needs one. (uses PublicRouteList.is_public)
        # TODO: step 2: Read the session from the cookies; a person with step 1 only has none and is refused (control step for AC-SEC-LGN-01-04). (uses SessionAuthenticationService.authenticate)
        # TODO: step 3: Any error in the session store or a permission lookup is a refusal with the standard body, never an allow (control step for AC-SEC-LGN-01-19). (uses session_dependency.require_session, ExceptionHandler.handle)
        raise NotImplementedError

