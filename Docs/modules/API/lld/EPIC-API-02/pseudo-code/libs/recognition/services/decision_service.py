"""
@file     libs/recognition/services/decision_service.py
@module   Session and credentials
@description
  Integrator developer gets the decision in the same call, with the threshold named.
  In plain words: Integrator developer gets the decision in the same call, with the threshold named. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/libs/recognition/services/decision_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API02-006
@subtask  ST-API02-006-BE-02
@contract C-API02-01, C-API02-02
"""

class DecisionService:
    """
    @class DecisionService
    @story US-API02-006
    @subtask ST-API02-006-BE-02
    @contract C-API02-01, C-API02-02
    @owasp A01 AC-SEC-API-02-14
    In plain words: part of Integrator developer gets the decision in the same call, with the threshold named.
    @dependencies none
    Class RTM: US-API02-006 | ST-API02-006-BE-02 | C-API02-01, C-API02-02 | A01 AC-SEC-API-02-14
    """

    def decide(self):
        """
        @method DecisionService.decide
        @story US-API02-006
        """
        # TODO: A request threshold below the platform minimum is raised or refused; a caller cannot loosen matching
        raise NotImplementedError

    def effective_threshold(self):
        """
        @method DecisionService.effective_threshold
        @story US-API02-006
        """
        # TODO: step 1: Read the site threshold (default 0.42) and the lowest value the platform allows for the tenant. (uses PolicyReaderPort.read)
        # TODO: step 2: If the request carries a threshold below the platform minimum, raise it to the minimum (or refuse; open point 2) and note that it was changed. (uses DecisionService.effective_threshold)
        # TODO: step 3: A threshold above the site value is allowed: a caller can only make matching stricter. (uses DecisionService.effective_threshold)
        # TODO: step 4: The reply names the threshold used; the log row notes the use of a request threshold. (uses DecisionService.decide)
        raise NotImplementedError

class Decision:
    """
    @class Decision
    @story US-API02-006
    @subtask ST-API02-006-BE-02
    @contract C-API02-01, C-API02-02
    In plain words: part of Integrator developer gets the decision in the same call, with the threshold named.
    @dependencies none
    Class RTM: US-API02-006 | ST-API02-006-BE-02 | C-API02-01, C-API02-02
    """

    def run(self):
        """
        @method Decision.run
        @story US-API02-006
        """
        # TODO: steps of Decision.run as the LLD slice describes them
        raise NotImplementedError

