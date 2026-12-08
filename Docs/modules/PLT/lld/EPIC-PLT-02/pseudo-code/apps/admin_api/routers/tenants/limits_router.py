"""
@file     apps/admin_api/routers/tenants/limits_router.py
@module   Access control
@description
  Platform user reads the limits and capabilities of a tenant.
  In plain words: Platform user reads the limits and capabilities of a tenant. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@lld-file docs/modules/PLT/lld/EPIC-PLT-02/LLD-EPIC-PLT-02-limits-and-features-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-02/pseudo-code/apps/admin_api/routers/tenants/limits_router.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT02-001
@subtask  ST-PLT02-001-BE-01
@contract C-PLT02-01
"""

class limits_router:
    """
    @class limits_router
    @story US-PLT02-001
    @subtask ST-PLT02-001-BE-01
    @contract C-PLT02-01
    In plain words: Platform user reads the limits and capabilities of a tenant.
    @dependencies none
    Class RTM: US-PLT02-001 | ST-PLT02-001-BE-01 | C-PLT02-01
    """

    def get_tenant_limits(self):
        """
        @method limits_router.get_tenant_limits
        @story US-PLT02-001
        """
        # TODO: steps of limits_router.get_tenant_limits as the LLD slice describes them
        raise NotImplementedError

class limits_router:
    """
    @class limits_router
    @story US-PLT02-002
    @subtask ST-PLT02-002-BE-01
    @contract C-PLT02-02
    In plain words: Platform user gets the list of tenants for the picker.
    @dependencies none
    Class RTM: US-PLT02-002 | ST-PLT02-002-BE-01 | C-PLT02-02
    """

    def get_tenant_picker(self):
        """
        @method limits_router.get_tenant_picker
        @story US-PLT02-002
        """
        # TODO: steps of limits_router.get_tenant_picker as the LLD slice describes them
        raise NotImplementedError

class limits_router:
    """
    @class limits_router
    @story US-PLT02-003
    @subtask ST-PLT02-003-BE-01
    @contract C-PLT02-03
    In plain words: Platform administrator saves limits and switches together.
    @dependencies none
    Class RTM: US-PLT02-003 | ST-PLT02-003-BE-01 | C-PLT02-03
    """

    def put_limits_and_features(self):
        """
        @method limits_router.put_limits_and_features
        @story US-PLT02-003
        """
        # TODO: steps of limits_router.put_limits_and_features as the LLD slice describes them
        raise NotImplementedError

    def put_limits(self):
        """
        @method limits_router.put_limits
        @story US-PLT02-003
        """
        # TODO: steps of limits_router.put_limits as the LLD slice describes them
        raise NotImplementedError

    def put_features(self):
        """
        @method limits_router.put_features
        @story US-PLT02-003
        """
        # TODO: steps of limits_router.put_features as the LLD slice describes them
        raise NotImplementedError

