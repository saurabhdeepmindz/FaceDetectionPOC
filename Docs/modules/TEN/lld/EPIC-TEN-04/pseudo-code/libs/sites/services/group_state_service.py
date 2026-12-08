"""
@file     libs/sites/services/group_state_service.py
@module   Configuration and delivery
@description
  GroupStateService get_group_state(tenant_id, group_id) returns GroupState; any error returns unknown.
  In plain words: GroupStateService get_group_state(tenant_id, group_id) returns GroupState; any error returns unknown. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-04
@lld-file docs/modules/TEN/lld/EPIC-TEN-04/LLD-EPIC-TEN-04-sites-and-groups-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-04/pseudo-code/libs/sites/services/group_state_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN04-005
@subtask  ST-TEN04-005-BE-01
@contract C-TEN04-05
"""

class GroupStateService:
    """
    @class GroupStateService
    @story US-TEN04-005
    @subtask ST-TEN04-005-BE-01
    @contract C-TEN04-05
    @owasp A01 AC-SEC-TEN-11-03
    @owasp A04 AC-SEC-TEN-11-09
    In plain words: GroupStateService get_group_state(tenant_id, group_id) returns GroupState; any error returns unknown.
    @dependencies none
    Class RTM: US-TEN04-005 | ST-TEN04-005-BE-01 | C-TEN04-05 | A01 AC-SEC-TEN-11-03; A04 AC-SEC-TEN-11-09
    """

    def run(self):
        """
        @method GroupStateService.run
        @story US-TEN04-005
        """
        # TODO: A terminal key of tenant A that names a group of tenant B is refused; nothing of tenant B is searched
        raise NotImplementedError

