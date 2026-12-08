"""
@file     libs/employees/policies/template_version_policy.py
@module   Security test set
@description
  TemplateVersionPolicy is_current. Suggested: an older version is never compared as if current; it stays marked.
  In plain words: TemplateVersionPolicy is_current. Suggested: an older version is never compared as if current; it stays marked. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-07/pseudo-code/libs/employees/policies/template_version_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-API07-007
@subtask  ST-API07-007-BE-02
"""

class TemplateVersionPolicy:
    """
    @class TemplateVersionPolicy
    @story US-API07-007
    @subtask ST-API07-007-BE-02
    @owasp A04 AC-SEC-API-07-21
    In plain words: TemplateVersionPolicy is_current. Suggested: an older version is never compared as if current; it stays marked.
    @dependencies none
    Class RTM: US-API07-007 | ST-API07-007-BE-02 | no contract | A04 AC-SEC-API-07-21
    """

    def run(self):
        """
        @method TemplateVersionPolicy.run
        @story US-API07-007
        """
        # TODO: An older model version is never compared as if current
        raise NotImplementedError

