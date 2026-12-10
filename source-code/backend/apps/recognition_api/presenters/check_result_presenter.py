"""
@file     apps/recognition_api/presenters/check_result_presenter.py
@module   Device API: terminal result
@description
  Builds the result block of a verify or identify reply.
  In plain words: a match says so; a completed non-match is still HTTP 200 and says why, so the terminal can show it without a second call; nothing about attendance is ever added.
@author   Project team
@version  0.1.0
@lld      EPIC-API-05
@lld-file docs/modules/API/lld/EPIC-API-05/LLD-EPIC-API-05-rest-contract-and-terminal-link-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API05-012
@contract C-API05-11
@subtask  ST-API05-012-BE-02
"""
from apps.recognition_api.schemas.recognition.check_result_schema import CheckResult

TEXT = {
    "matched": ("Recognised.", None, None),
    "verify": ("This face does not match the person.", "Try again, facing the camera, or use another way to sign in.", "BELOW_THRESHOLD"),
    "identify": ("No enrolled person in this group matches this face.", "Try again, or ask an administrator whether the person is enrolled.", "NO_MATCH_IN_GROUP"),
}


class CheckResultPresenter:
    """
    @class CheckResultPresenter
    @story US-API05-012
    @subtask ST-API05-012-BE-02
    @contract C-API05-11
    In plain words: `present(matched, kind)` with kind verify or identify returns the block as a dict; `_reason_on_no_match` picks the code and the text.
    @dependencies CheckResult
    Class RTM: US-API05-012 | ST-API05-012-BE-02 | C-API05-11
    """

    def present(self, matched: bool, kind: str) -> dict:
        if matched:
            message, hint, reason = TEXT["matched"]
        else:
            message, hint, reason = self._reason_on_no_match(kind)
        return CheckResult(decision="matched" if matched else "not_matched", reason=reason, message=message, hint=hint).model_dump(mode="json")  # type: ignore[arg-type]

    @staticmethod
    def _reason_on_no_match(kind: str) -> tuple[str, str | None, str | None]:
        return TEXT["identify"] if kind == "identify" else TEXT["verify"]
