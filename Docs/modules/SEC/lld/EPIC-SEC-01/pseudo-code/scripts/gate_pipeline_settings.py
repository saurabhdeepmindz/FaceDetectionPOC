"""
@file     scripts/gate_pipeline_settings.py
@module   Configuration and delivery
@description
  main line protected, change author is not the only releaser, runners isolated, secrets in the secret service.
  In plain words: main line protected, change author is not the only releaser, runners isolated, secrets in the secret service. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/gate_pipeline_settings.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-024
@subtask  ST-SEC01-024-BE-02
"""

class PipelineSettingsGate:
    """
    @class PipelineSettingsGate
    @story US-SEC01-024
    @subtask ST-SEC01-024-BE-02
    @owasp A06 AC-SEC-PLT-35
    @owasp A08 AC-SEC-PLT-35
    In plain words: main line protected, change author is not the only releaser, runners isolated, secrets in the secret service.
    @dependencies pipeline-settings.json
    Class RTM: US-SEC01-024 | ST-SEC01-024-BE-02 | no contract | A06 AC-SEC-PLT-35; A08 AC-SEC-PLT-35
    """

    def verify(self, settings_export):
        """
        @method PipelineSettingsGate.verify
        @story US-SEC01-024
        """
        # TODO: step 1: Fail unless the export shows: main line protected, review required, the change author cannot be the only releaser, runners isolated, secrets in the secret service (uses `pipeline-settings.json`)
        raise NotImplementedError

