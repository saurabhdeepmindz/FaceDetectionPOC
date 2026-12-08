"""
@file     libs/common/policies/sandbox_key_policy.py
@module   Device API: enrolment
@description
  Tells a test key (sandbox) from a live key by its id.
  In plain words: a key id that starts with sk_test_ is a test key.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/common/policies/sandbox_key_policy.py
@lld-synced v0.1
@status   built
@story    US-API01-012
@subtask  ST-API01-012-BE-02
"""
SANDBOX_KEY_PREFIX = "sk_test_"


class SandboxKeyPolicy:
    """
    @class SandboxKeyPolicy
    @story US-API01-012
    @subtask ST-API01-012-BE-02
    In plain words: `is_test_key(key_id)` is true for ids that start with `sk_test_`; anything that is not text is not a test key.
    @dependencies none
    Class RTM: US-API01-012 | ST-API01-012-BE-02 | no contract
    """

    @staticmethod
    def is_test_key(key_id: object) -> bool:
        """
        @method SandboxKeyPolicy.is_test_key
        @story US-API01-012
        """
        return isinstance(key_id, str) and key_id.startswith(SANDBOX_KEY_PREFIX)
