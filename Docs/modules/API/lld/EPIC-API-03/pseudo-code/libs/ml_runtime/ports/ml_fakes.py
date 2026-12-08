"""
@file     libs/ml_runtime/ports/ml_fakes.py
@module   Platform security
@description
  FakeBurstSignals: ; FakeInfraredStats.
  In plain words: FakeBurstSignals: ; FakeInfraredStats. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/ml_runtime/ports/ml_fakes.py
@lld-synced v0.1
@status   pseudo
@story    US-API03-002
@subtask  ST-API03-002-BE-04
"""

class FakeLivePersonModel:
    """
    @class FakeLivePersonModel
    @story US-API03-002
    @subtask ST-API03-002-BE-04
    In plain words: part of FakeBurstSignals: ; FakeInfraredStats.
    @dependencies none
    Class RTM: US-API03-002 | ST-API03-002-BE-04 | no contract
    """

    def score(self):
        """
        @method FakeLivePersonModel.score
        @story US-API03-002
        """
        # TODO: steps of FakeLivePersonModel.score as the LLD slice describes them
        raise NotImplementedError

    def burst_signals(self):
        """
        @method FakeLivePersonModel.burst_signals
        @story US-API03-002
        """
        # TODO: steps of FakeLivePersonModel.burst_signals as the LLD slice describes them
        raise NotImplementedError

    def infrared_stats(self):
        """
        @method FakeLivePersonModel.infrared_stats
        @story US-API03-002
        """
        # TODO: steps of FakeLivePersonModel.infrared_stats as the LLD slice describes them
        raise NotImplementedError

class FakeBurstSignals:
    """
    @class FakeBurstSignals
    @story US-API03-002
    @subtask ST-API03-002-BE-04
    In plain words: part of FakeBurstSignals: ; FakeInfraredStats.
    @dependencies none
    Class RTM: US-API03-002 | ST-API03-002-BE-04 | no contract
    """

    def run(self):
        """
        @method FakeBurstSignals.run
        @story US-API03-002
        """
        # TODO: steps of FakeBurstSignals.run as the LLD slice describes them
        raise NotImplementedError

class FakeInfraredStats:
    """
    @class FakeInfraredStats
    @story US-API03-002
    @subtask ST-API03-002-BE-04
    In plain words: part of FakeBurstSignals: ; FakeInfraredStats.
    @dependencies none
    Class RTM: US-API03-002 | ST-API03-002-BE-04 | no contract
    """

    def run(self):
        """
        @method FakeInfraredStats.run
        @story US-API03-002
        """
        # TODO: steps of FakeInfraredStats.run as the LLD slice describes them
        raise NotImplementedError

