"""
@file     libs/common/policies/forbidden_field_policy.py
@module   Front-end shared pieces
@description
  assert_clean. Template; key hash; password hash; second-factor secret.
  In plain words: assert_clean. Template; key hash; password hash; second-factor secret. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-07/pseudo-code/libs/common/policies/forbidden_field_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-API07-008
@subtask  ST-API07-008-BE-01
"""

class ForbiddenFieldPolicy:
    """
    @class ForbiddenFieldPolicy
    @story US-API07-008
    @subtask ST-API07-008-BE-01
    @owasp A02 AC-SEC-API-07-16
    In plain words: assert_clean. Template; key hash; password hash; second-factor secret.
    @dependencies none
    Class RTM: US-API07-008 | ST-API07-008-BE-01 | no contract | A02 AC-SEC-API-07-16
    """

    def forbidden_fields(self):
        """
        @method ForbiddenFieldPolicy.forbidden_fields
        @story US-API07-008
        """
        # TODO: No reply shape holds a template, key hash, password hash or second-factor secret
        raise NotImplementedError

    def embedding(self):
        """
        @method ForbiddenFieldPolicy.embedding
        @story US-API07-008
        """
        # TODO: No reply shape holds a template, key hash, password hash or second-factor secret
        raise NotImplementedError

    def token(self):
        """
        @method ForbiddenFieldPolicy.token
        @story US-API07-008
        """
        # TODO: No reply shape holds a template, key hash, password hash or second-factor secret
        raise NotImplementedError

