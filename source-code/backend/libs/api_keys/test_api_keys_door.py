"""
@file     libs/api_keys/test_api_keys_door.py
@module   Session and credentials
@description
  Supporting test of a library door: every name in `__all__` resolves and the named classes are exported.
  In plain words: the door lists what it says it lists.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-SEC01-013
@subtask  ST-SEC01-013-BE-05
"""
import libs.api_keys as door

MUST_EXPORT = ['ApiKeyModel', 'ApiKeyRepository', 'KeyService', 'KeyStatusPolicy', 'KeyVerificationService']


class TestDoor:
    """
    @class TestDoor
    @story US-SEC01-013
    @subtask ST-SEC01-013-BE-05
    In plain words: the tests of the door (supporting, no TC id).
    """

    def test_every_exported_name_resolves(self):
        """
        @tc -
        @story US-SEC01-013
        """
        assert door.__all__ and len(set(door.__all__)) == len(door.__all__)
        for name in door.__all__:
            assert getattr(door, name) is not None, name

    def test_the_named_classes_are_exported(self):
        """
        @tc -
        @story US-SEC01-013
        """
        assert not set(MUST_EXPORT) - set(door.__all__)
