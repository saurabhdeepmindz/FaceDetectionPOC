"""
@file     tests/security/test_link_check_controls.py
@module   Session and credentials
@description
  Security test of the link rules for AC-SEC-LGN-01-07.
  In plain words: a link is one-time in effect, cannot be guessed, expires, a newer one cancels the older; a bad link changes nothing.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/security/test_link_check_controls.py
@lld-synced v0.1
@status   built
@story    US-LGN01-007
@subtask  ST-LGN01-007-BE-11
@contract C-LGN01-06
@owasp   A07 AC-SEC-LGN-01-07
"""
from libs.accounts.services.link_check_service import CHECKS_PER_MINUTE
from tests.api.link_app_kit import LinkKit


class TestLinkCheckControls:
    """
    @class TestLinkCheckControls
    @story US-LGN01-007
    @subtask ST-LGN01-007-BE-11
    @owasp A07 AC-SEC-LGN-01-07
    In plain words: the link rules as a security case.
    """

    def test_ac_sec_lgn_01_07(self):
        """@tc TC-LGN01-007-S01"""
        kit = LinkKit()
        first = kit.issue()
        assert len(first) >= 43 and first != kit.issue()          # long, random, never the same twice
        assert kit.check(first).status_code == 410                  # the newer link cancelled it
        second = kit.issue()
        assert kit.check(second).status_code == 200
        assert [(r.used_at, r.cancelled_at) for r in kit.raw_row() if r.token_hash][-1] == (None, None)  # a check changes nothing
        kit.clock.advance(days=8)
        assert kit.check(second).status_code == 410                 # expired
        assert all(r.token_hash and first not in r.token_hash for r in kit.raw_row())  # only hashes stored

    def test_guessing_is_limited_by_source_and_never_succeeds(self):
        """@tc TC-LGN01-007-S01"""
        kit = LinkKit()
        codes = {kit.check(f"{i:043d}").status_code for i in range(CHECKS_PER_MINUTE + 5)}
        assert codes == {410, 429}
