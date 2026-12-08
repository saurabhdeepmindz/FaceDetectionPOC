"""
@file     libs/deployment/services/bundle_signing_service.py
@module   Platform security
@description
  BundleSigningService sign. Run in the pipeline at release; the private key comes from SigningKeyPort.
  In plain words: BundleSigningService sign. Run in the pipeline at release; the private key comes from SigningKeyPort. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-08/pseudo-code/libs/deployment/services/bundle_signing_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API08-009
@subtask  ST-API08-009-BE-01
@contract C-API08-06
"""

class BundleSigningService:
    """
    @class BundleSigningService
    @story US-API08-009
    @subtask ST-API08-009-BE-01
    @contract C-API08-06
    In plain words: BundleSigningService sign. Run in the pipeline at release; the private key comes from SigningKeyPort.
    @dependencies none
    Class RTM: US-API08-009 | ST-API08-009-BE-01 | C-API08-06
    """

    def run(self):
        """
        @method BundleSigningService.run
        @story US-API08-009
        """
        # TODO: steps of BundleSigningService.run as the LLD slice describes them
        raise NotImplementedError

