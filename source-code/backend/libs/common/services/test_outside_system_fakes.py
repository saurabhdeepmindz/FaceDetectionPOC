"""
@file     libs/common/services/test_outside_system_fakes.py
@module   Configuration and delivery
@description
  Tests of the stand-in outside system.
  In plain words: checks the stand-in answers, waits or fails as set, so later tests can rely on it.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/outside_system_fakes.py
@lld-synced v0.1
@status   built
@story    US-SEC01-027
@subtask  ST-SEC01-027-BE-03
"""
import pytest

from libs.common.errors.outside_system_exception import OutsideSystemException
from libs.common.ports.outside_system_port import OutsideSystemPort
from libs.common.services.outside_system_fakes import OutsideSystemFake


class TestOutsideSystemFakes:
    """
    @class TestOutsideSystemFakes
    @story US-SEC01-027
    @subtask ST-SEC01-027-BE-03
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_modes(self):
        """
        @tc -
        @story US-SEC01-027
        In plain words: ok answers, slow waits then answers, fail raises a 503 failure; each call is counted.
        """
        waits: list[float] = []
        fake = OutsideSystemFake(slow_seconds=7.0, sleep=waits.append)
        assert isinstance(fake, OutsideSystemPort)
        assert fake.invoke({"to": "x"}) == {"status": "ok"} and fake.last_request == {"to": "x"}
        fake.set_mode("slow")
        assert fake.invoke({}) == {"status": "ok"} and waits == [7.0]
        fake.set_mode("fail")
        with pytest.raises(OutsideSystemException) as caught:
            fake.invoke({})
        assert caught.value.status_code == 503 and fake.calls == 3

    def test_unknown_mode_is_refused(self):
        """
        @tc -
        @story US-SEC01-027
        In plain words: a mode other than ok, slow or fail is refused.
        """
        with pytest.raises(ValueError):
            OutsideSystemFake().set_mode("explode")

    def test_port_cannot_be_used_directly(self):
        """
        @tc -
        @story US-SEC01-027
        In plain words: the port is a contract only; it cannot be created without an adapter.
        """
        with pytest.raises(TypeError):
            OutsideSystemPort()  # type: ignore[abstract]
