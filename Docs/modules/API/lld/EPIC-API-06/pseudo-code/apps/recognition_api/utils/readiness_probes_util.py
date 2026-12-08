"""
@file     apps/recognition_api/utils/readiness_probes_util.py
@module   Access control
@description
  Readiness route that fails closed.
  In plain words: Readiness route that fails closed. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-06/pseudo-code/apps/recognition_api/utils/readiness_probes_util.py
@lld-synced v0.1
@status   pseudo
@story    US-API06-002
@subtask  ST-API06-002-BE-04
@contract C-API06-02
"""

class ModelsLoadedProbe:
    """
    @class ModelsLoadedProbe
    @story US-API06-002
    @subtask ST-API06-002-BE-04
    @contract C-API06-02
    In plain words: part of Readiness route that fails closed.
    @dependencies ModelIntegrityCheck.verify
    Class RTM: US-API06-002 | ST-API06-002-BE-04 | C-API06-02
    """

    def check(self):
        """
        @method ModelsLoadedProbe.check
        @story US-API06-002
        """
        # TODO: step 1: Ask `libs.ml_runtime` through its door whether the detector, pose, embedder and live-person models are loaded and their checksums matched at start-up. False while warming (AC-API-06-03). (uses `ModelIntegrityCheck.verify` (EPIC-SEC-01))
        raise NotImplementedError

class DatabaseProbe:
    """
    @class DatabaseProbe
    @story US-API06-002
    @subtask ST-API06-002-BE-04
    @contract C-API06-02
    In plain words: part of Readiness route that fails closed.
    @dependencies none
    Class RTM: US-API06-002 | ST-API06-002-BE-04 | C-API06-02
    """

    def run(self):
        """
        @method DatabaseProbe.run
        @story US-API06-002
        """
        # TODO: steps of DatabaseProbe.run as the LLD slice describes them
        raise NotImplementedError

