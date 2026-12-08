"""
@file     libs/employees/policies/test_template_version_policy.py
@module   Security test set
@description
  Store only versioned templates, protected row by row.
  In plain words: Store only versioned templates, protected row by row. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-07/pseudo-code/libs/employees/policies/test_template_version_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-API07-007
@subtask  ST-API07-007-BE-03
"""

class TestTemplateVersionPolicy:
    """
    @class TestTemplateVersionPolicy
    @story US-API07-007
    @subtask ST-API07-007-BE-03
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_older_version_not_compared(self):
        """
        @tc TC-API07-007-J01
        @story US-API07-007
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

