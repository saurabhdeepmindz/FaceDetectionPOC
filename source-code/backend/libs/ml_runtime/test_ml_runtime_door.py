"""
@file     libs/ml_runtime/test_ml_runtime_door.py
@module   Input handling
@description
  Supporting test of the ml_runtime door: every name in `__all__` resolves and the too-large refusal is reachable from the common door.
  In plain words: the door lists what it says it lists.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-SEC01-008
@subtask  ST-SEC01-008-BE-05
"""
import libs.ml_runtime as door


class TestMlRuntimeDoor:
    """
    @class TestMlRuntimeDoor
    @story US-SEC01-008
    @subtask ST-SEC01-008-BE-05
    In plain words: the tests of the door (supporting, no TC id).
    """

    def test_every_exported_name_resolves(self):
        """
        @tc -
        @story US-SEC01-008
        """
        assert door.__all__
        for name in door.__all__:
            assert getattr(door, name) is not None, name

    def test_the_door_lists_the_image_check_and_the_model_check(self):
        """
        @tc -
        @story US-SEC01-008
        """
        assert {"ImageCheckService", "CheckedImage", "InvalidImageException", "ModelIntegrityService", "ModelIntegrityException"} <= set(door.__all__)

    def test_the_too_large_refusal_comes_from_the_common_door(self):
        """
        @tc -
        @story US-SEC01-008
        In plain words: ST-SEC01-008-BE-03 lives in libs/common (rule: a library is imported only through its door).
        """
        from libs.common import PayloadTooLargeException

        assert PayloadTooLargeException.http_status == 413
