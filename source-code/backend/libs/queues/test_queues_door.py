"""
@file     libs/queues/test_queues_door.py
@module   Input handling
@description
  Supporting test of the queues door: every name in `__all__` resolves, and nothing else leaks out.
  In plain words: the door lists what it says it lists.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-SEC01-012
@subtask  ST-SEC01-012-BE-03
"""
import libs.queues as door


class TestQueuesDoor:
    """
    @class TestQueuesDoor
    @story US-SEC01-012
    @subtask ST-SEC01-012-BE-03
    In plain words: the tests of the door (supporting, no TC id).
    """

    def test_every_exported_name_resolves(self):
        """
        @tc -
        @story US-SEC01-012
        """
        assert door.__all__, "the door exports nothing"
        for name in door.__all__:
            assert getattr(door, name) is not None, name

    def test_the_door_lists_the_queue_port_the_registry_and_the_refusal(self):
        """
        @tc -
        @story US-SEC01-012
        """
        assert set(door.__all__) == {"JobNamesService", "JobQueuePort", "JobRejectedError"}
        assert list(door.__all__) == sorted(door.__all__)
