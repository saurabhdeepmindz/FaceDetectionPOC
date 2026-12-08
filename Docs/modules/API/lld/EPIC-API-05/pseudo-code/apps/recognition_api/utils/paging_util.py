"""
@file     apps/recognition_api/utils/paging_util.py
@module   Error handling
@description
  Idempotency-Key and paging on list calls.
  In plain words: Idempotency-Key and paging on list calls. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-05
@lld-file docs/modules/API/lld/EPIC-API-05/LLD-EPIC-API-05-rest-contract-and-terminal-link-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-05/pseudo-code/apps/recognition_api/utils/paging_util.py
@lld-synced v0.1
@status   pseudo
@story    US-API05-006
@subtask  ST-API05-006-BE-02
@contract C-API05-06
"""

class PagingUtil:
    """
    @class PagingUtil
    @story US-API05-006
    @subtask ST-API05-006-BE-02
    @contract C-API05-06
    In plain words: Idempotency-Key and paging on list calls.
    @dependencies none
    Class RTM: US-API05-006 | ST-API05-006-BE-02 | C-API05-06
    """

    def clamp_limit(self):
        """
        @method PagingUtil.clamp_limit
        @story US-API05-006
        """
        # TODO: step 1: Default 50; a `limit` above 200 is cut to 200 (or refused; Annex D.1 allows either; suggested: cut); below 1 is refused.
        raise NotImplementedError

    def encode_cursor(self):
        """
        @method PagingUtil.encode_cursor
        @story US-API05-006
        """
        # TODO: step 1: Build an opaque cursor from the last key of the page, signed with the tenant id so a cursor of another tenant is refused (A01). `decode_cursor` checks the signature and gives 400 on a bad cursor.
        raise NotImplementedError

    def decode_cursor(self):
        """
        @method PagingUtil.decode_cursor
        @story US-API05-006
        """
        # TODO: steps of PagingUtil.decode_cursor as the LLD slice describes them
        raise NotImplementedError

