"""
@file     apps/admin_api/routers/workspace/policy_router.py
@module   Access control
@description
  Read the tenant's policy values and allowed ranges (server).
  In plain words: Read the tenant's policy values and allowed ranges (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@lld-file docs/modules/TEN/lld/EPIC-TEN-06/LLD-EPIC-TEN-06-match-strictness-and-policy-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-06/pseudo-code/apps/admin_api/routers/workspace/policy_router.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN06-001
@subtask  ST-TEN06-001-BE-10
@contract C-TEN06-01
"""

class policy_router:
    """
    @class policy_router
    @story US-TEN06-001
    @subtask ST-TEN06-001-BE-10
    @contract C-TEN06-01
    In plain words: Read the tenant's policy values and allowed ranges (server).
    @dependencies PolicyAccessDependency.read, PolicyPresenter.present_read, PolicyService.read
    Class RTM: US-TEN06-001 | ST-TEN06-001-BE-10 | C-TEN06-01
    """

    def get_policy(self):
        """
        @method policy_router.get_policy
        @story US-TEN06-001
        """
        # TODO: step 1: 1 Guard runs (`PolicyAccessDependency.read`: session valid, role Tenant Admin or Viewer, tenant from session; any identifier in path, query or body is refused and the attempt is recorded). 2 One call `PolicyService.read`. 3 Return `PolicyPresenter.present_read`. (uses `PolicyAccessDependency.read`, `PolicyService.read`, `PolicyPresenter.present_read`)
        raise NotImplementedError

