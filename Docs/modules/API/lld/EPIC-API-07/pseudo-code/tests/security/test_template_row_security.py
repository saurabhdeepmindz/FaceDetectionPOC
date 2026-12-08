"""
@file     tests/security/test_template_row_security.py
@module   Security test set
@description
  Store only versioned templates, protected row by row.
  In plain words: Store only versioned templates, protected row by row. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-07/pseudo-code/tests/security/test_template_row_security.py
@lld-synced v0.1
@status   pseudo
@story    US-API07-007
@subtask  ST-API07-007-BE-05
"""

class TestTemplateRowSecurity:
    """
    @class TestTemplateRowSecurity
    @story US-API07-007
    @subtask ST-API07-007-BE-05
    @owasp A02 AC-SEC-API-07-20
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_other_database_role_refused(self):
        """
        @tc TC-API07-007-S01
        @story US-API07-007
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

    def test_rls_limits_rows_to_transaction_tenant(self):
        """
        @tc TC-API07-007-S02
        @story US-API07-007
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

