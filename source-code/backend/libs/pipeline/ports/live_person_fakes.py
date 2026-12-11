"""
@file     libs/pipeline/ports/live_person_fakes.py
@module   Platform security
@description
  Stand-in live-person check for development and test.
  In plain words: everyone is live; the challenge `test-ok` is accepted once.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/pipeline/ports/live_person_fakes.py
@lld-synced v0.1
@status   built
@story    US-API01-003
@subtask  ST-API01-003-BE-02
"""

from libs.ml_runtime import DecodedImage
from libs.pipeline.ports.live_person_port import LiveVerdict, Tier

OK_CHALLENGE = "test-ok"


class FakeLivePerson:
    """
    @class FakeLivePerson
    @story US-API01-003
    @subtask ST-API01-003-BE-02
    In plain words: `check(images, tier)` is live with score 0.99 and the signal `stand_in`; `consume_challenge` is True only for the text `test-ok`, every time.
    Development and test only (see FakePresenceGate).
    @dependencies LivePersonPort
    Class RTM: US-API01-003 | ST-API01-003-BE-02 | no contract
    """

    def consume_challenge(self, tenant_id: str, challenge_id: str) -> bool:
        """
        @method FakeLivePerson.consume_challenge
        @story US-API01-003
        """
        return challenge_id == OK_CHALLENGE

    def check(self, images: list[DecodedImage], tier: Tier, pass_mark: float | None = None, allow_challenge: bool = False, flash_key: str | None = None) -> LiveVerdict:
        """
        @method FakeLivePerson.check
        @story US-API01-003
        """
        return LiveVerdict(is_live=True, tier=tier, score=0.99, signals={"stand_in": 1.0})
