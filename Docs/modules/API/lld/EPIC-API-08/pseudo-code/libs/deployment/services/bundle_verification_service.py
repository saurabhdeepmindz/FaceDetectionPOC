"""
@file     libs/deployment/services/bundle_verification_service.py
@module   Platform security
@description
  _check_file_hashes. Refuses an unsigned or changed bundle and changes nothing.
  In plain words: _check_file_hashes. Refuses an unsigned or changed bundle and changes nothing. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-08/pseudo-code/libs/deployment/services/bundle_verification_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API08-009
@subtask  ST-API08-009-BE-02
@contract C-API08-06
"""

class BundleVerificationService:
    """
    @class BundleVerificationService
    @story US-API08-009
    @subtask ST-API08-009-BE-02
    @contract C-API08-06
    @owasp A08 AC-SEC-API-08-08
    In plain words: _check_file_hashes. Refuses an unsigned or changed bundle and changes nothing.
    @dependencies none
    Class RTM: US-API08-009 | ST-API08-009-BE-02 | C-API08-06 | A08 AC-SEC-API-08-08
    """

    def verify_update_bundle(self):
        """
        @method BundleVerificationService.verify_update_bundle
        @story US-API08-009
        """
        # TODO: step 1: Read the manifest and the signature file from the bundle. (uses bundle layout)
        # TODO: step 2: `_check_signature`: verify the signature over the manifest with the public key inside the package; failure raises `BundleSignatureException` (control A08). (uses SigningKeyPort.public_key)
        # TODO: step 3: `_check_file_hashes`: compare the SHA-256 of every file with the manifest; any difference raises the same exception (control A08). (uses hashlib)
        # TODO: step 4: Only after both checks return control to the install script; nothing was written before this point. (uses install.sh)
        raise NotImplementedError

    def _check_signature(self):
        """
        @method BundleVerificationService._check_signature
        @story US-API08-009
        """
        # TODO: An unsigned or changed update bundle is refused and nothing changes
        raise NotImplementedError

