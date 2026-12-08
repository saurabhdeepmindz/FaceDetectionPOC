"""
@file     apps/admin_api/utils/test_no_store_response_util.py
@module   Session and credentials
@description
  Unit test of the no-store marker.
  In plain words: headers are set and replaced.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/apps/admin_api/utils/test_no_store_response_util.py
@lld-synced v0.1
@status   built
@story    US-LGN01-008
@subtask  ST-LGN01-008-BE-09
@contract C-LGN01-07
@owasp   A02 AC-SEC-LGN-01-14
"""
from fastapi.responses import JSONResponse

from apps.admin_api.utils.no_store_response_util import NoStoreResponseUtil


class TestNoStoreResponseUtil:
    def test_headers_are_set_and_the_response_is_returned(self):
        """@tc TC-LGN01-008-S02"""
        r = JSONResponse({"a": 1}, headers={"Cache-Control": "max-age=60"})
        assert NoStoreResponseUtil.apply(r) is r
        assert r.headers["cache-control"] == "no-store" and r.headers["pragma"] == "no-cache"
