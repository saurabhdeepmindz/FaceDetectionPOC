"""
@file     config/secret_source.py
@module   Access control
@description
  FileSecretSource read. read(name) returns the value or raises MissingSecretException; FileSecretSource reads <NAME>_FILE.
  In plain words: FileSecretSource read. read(name) returns the value or raises MissingSecretException; FileSecretSource reads <NAME>_FILE. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-08/pseudo-code/config/secret_source.py
@lld-synced v0.1
@status   pseudo
@story    US-API08-013
@subtask  ST-API08-013-BE-01
@contract C-API08-05
"""

class EnvSecretSource:
    """
    @class EnvSecretSource
    @story US-API08-013
    @subtask ST-API08-013-BE-01
    @contract C-API08-05
    @owasp A02 AC-SEC-API-08-13
    In plain words: part of FileSecretSource read. read(name) returns the value or raises MissingSecretException; FileSecretSource reads <NAME>_FILE.
    @dependencies none
    Class RTM: US-API08-013 | ST-API08-013-BE-01 | C-API08-05 | A02 AC-SEC-API-08-13
    """

    def read(self):
        """
        @method EnvSecretSource.read
        @story US-API08-013
        """
        # TODO: No secret in repository, images, fixtures or logs; secrets arrive from the store
        raise NotImplementedError

class FileSecretSource:
    """
    @class FileSecretSource
    @story US-API08-013
    @subtask ST-API08-013-BE-01
    @contract C-API08-05
    In plain words: part of FileSecretSource read. read(name) returns the value or raises MissingSecretException; FileSecretSource reads <NAME>_FILE.
    @dependencies none
    Class RTM: US-API08-013 | ST-API08-013-BE-01 | C-API08-05
    """

    def run(self):
        """
        @method FileSecretSource.run
        @story US-API08-013
        """
        # TODO: steps of FileSecretSource.run as the LLD slice describes them
        raise NotImplementedError

