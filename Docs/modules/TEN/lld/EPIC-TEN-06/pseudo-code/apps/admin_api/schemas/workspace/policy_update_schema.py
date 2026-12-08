"""
@file     apps/admin_api/schemas/workspace/policy_update_schema.py
@module   Input handling
@description
  Save the tenant's policy values (server).
  In plain words: Save the tenant's policy values (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@lld-file docs/modules/TEN/lld/EPIC-TEN-06/LLD-EPIC-TEN-06-match-strictness-and-policy-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-06/pseudo-code/apps/admin_api/schemas/workspace/policy_update_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN06-002
@subtask  ST-TEN06-002-BE-01
@contract C-TEN06-02
"""

class PolicyUpdateSchema:
    """
    @class PolicyUpdateSchema
    @story US-TEN06-002
    @subtask ST-TEN06-002-BE-01
    @contract C-TEN06-02
    @owasp A03 AC-SEC-TEN-13-05
    @owasp A03 AC-SEC-TEN-13-06
    In plain words: Save the tenant's policy values (server).
    @dependencies none
    Class RTM: US-TEN06-002 | ST-TEN06-002-BE-01 | C-TEN06-02 | A03 AC-SEC-TEN-13-05; A03 AC-SEC-TEN-13-06
    """

    def validate_fields(self):
        """
        @method PolicyUpdateSchema.validate_fields
        @story US-TEN06-002
        """
        # TODO: step 1: 1 Four fields required. 2 Numbers must be finite, not negative, whole where stated. 3 Absolute sanity bound and length of the raw text. 4 Unknown field (tenant_id, site_id) is refused. 5 Markup or quote characters fail the type check. (uses Pydantic, platform request-schema rules)
        raise NotImplementedError

