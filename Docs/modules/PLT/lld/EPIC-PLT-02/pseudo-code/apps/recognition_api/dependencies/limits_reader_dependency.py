"""
@file     apps/recognition_api/dependencies/limits_reader_dependency.py
@module   Session and credentials
@description
  Calls over the tenant's limit are refused with 429 and the quota headers.
  In plain words: Calls over the tenant's limit are refused with 429 and the quota headers. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@lld-file docs/modules/PLT/lld/EPIC-PLT-02/LLD-EPIC-PLT-02-limits-and-features-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-02/pseudo-code/apps/recognition_api/dependencies/limits_reader_dependency.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT02-005
@subtask  ST-PLT02-005-BE-05
"""

class limits_reader_dependency:
    """
    @class limits_reader_dependency
    @story US-PLT02-005
    @subtask ST-PLT02-005-BE-05
    @owasp A04 AC-SEC-PLT-06-09
    In plain words: Calls over the tenant's limit are refused with 429 and the quota headers.
    @dependencies none
    Class RTM: US-PLT02-005 | ST-PLT02-005-BE-05 | no contract | A04 AC-SEC-PLT-06-09
    """

    def read_effective_limit(self):
        """
        @method limits_reader_dependency.read_effective_limit
        @story US-PLT02-005
        """
        # TODO: A failed limit lookup or counter store refuses the call and never allows it without a limit
        raise NotImplementedError

