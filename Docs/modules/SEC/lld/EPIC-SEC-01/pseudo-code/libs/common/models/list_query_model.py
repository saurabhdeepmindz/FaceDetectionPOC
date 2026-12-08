"""
@file     libs/common/models/list_query_model.py
@module   Input handling
@description
  refuses names off  / ;  1..200 (default 50); opaque.
  In plain words: refuses names off  / ;  1..200 (default 50); opaque. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/models/list_query_model.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-005
@subtask  ST-SEC01-005-BE-02
"""

class ListQueryModel:
    """
    @class ListQueryModel
    @story US-SEC01-005
    @subtask ST-SEC01-005-BE-02
    @owasp A03 AC-SEC-PLT-16
    In plain words: refuses names off  / ;  1..200 (default 50); opaque.
    @dependencies ALLOWED_FILTERS, ALLOWED_SORT, RequestLimitService.cap_page_size
    Class RTM: US-SEC01-005 | ST-SEC01-005-BE-02 | no contract | A03 AC-SEC-PLT-16
    """

    def check_sort_and_filters(self):
        """
        @method ListQueryModel.check_sort_and_filters
        @story US-SEC01-005
        """
        # TODO: step 1: Refuse a sort or filter name that is not in the contract's allowed list (uses `ALLOWED_SORT`, `ALLOWED_FILTERS`)
        # TODO: step 2: `limit` 1 to 200 (default 50); an out-of-range value is refused, not clipped (uses `RequestLimitService.cap_page_size`)
        raise NotImplementedError

