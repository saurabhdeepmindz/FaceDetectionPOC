"""
@file     tests/load/locustfile.py
@module   Access control
@description
  FdapiUser verify_task; identify_task; enrol_task. Three weighted tasks over the public calls with synthetic photos.
  In plain words: FdapiUser verify_task; identify_task; enrol_task. Three weighted tasks over the public calls with synthetic photos. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-09
@lld-file docs/modules/API/lld/EPIC-API-09/LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-09/pseudo-code/tests/load/locustfile.py
@lld-synced v0.1
@status   pseudo
@story    US-API09-016
@subtask  ST-API09-016-IN-01
"""

class FdapiUser:
    """
    @class FdapiUser
    @story US-API09-016
    @subtask ST-API09-016-IN-01
    In plain words: part of FdapiUser verify_task; identify_task; enrol_task. Three weighted tasks over the public calls with synthetic photos.
    @dependencies none
    Class RTM: US-API09-016 | ST-API09-016-IN-01 | no contract
    """

    def run(self):
        """
        @method FdapiUser.run
        @story US-API09-016
        """
        # TODO: steps of FdapiUser.run as the LLD slice describes them
        raise NotImplementedError

class TestLocustfile:
    """
    @class TestLocustfile
    @story US-API09-016
    @subtask ST-API09-016-IN-01
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_placeholder(self):
        """
        @tc -
        @story US-API09-016
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

