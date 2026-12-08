"""
@file     apps/admin_api/dependencies/public_routes.py
@module   Session and credentials
@description
  Server refuses every protected request without a session, and any check that fails.
  In plain words: Server refuses every protected request without a session, and any check that fails. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/apps/admin_api/dependencies/public_routes.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-013
@subtask  ST-LGN01-013-BE-02
"""

class PublicRouteList:
    """
    @class PublicRouteList
    @story US-LGN01-013
    @subtask ST-LGN01-013-BE-02
    @owasp A01 AC-SEC-LGN-01-18
    In plain words: Server refuses every protected request without a session, and any check that fails.
    @dependencies none
    Class RTM: US-LGN01-013 | ST-LGN01-013-BE-02 | no contract | A01 AC-SEC-LGN-01-18
    """

    def paths(self):
        """
        @method PublicRouteList.paths
        @story US-LGN01-013
        """
        # TODO: Every route is on the written public list or needs a session; a route added without a guard fails the build
        raise NotImplementedError

    def is_public(self):
        """
        @method PublicRouteList.is_public
        @story US-LGN01-013
        """
        # TODO: Every route is on the written public list or needs a session; a route added without a guard fails the build
        raise NotImplementedError

