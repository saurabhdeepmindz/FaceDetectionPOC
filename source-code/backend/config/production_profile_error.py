"""
@file     config/production_profile_error.py
@module   Configuration and delivery
@description
  The error that stops start-up when the production profile is open.
  In plain words: the one error raised at start-up when a setting is open in production; it names settings, never values.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source none (helper for ProductionProfileValidator)
@lld-synced v0.1
@status   built
@story    US-SEC01-022
@subtask  ST-SEC01-022-BE-01
"""


class ProductionProfileError(RuntimeError):
    """
    @class ProductionProfileError
    @story US-SEC01-022
    @subtask ST-SEC01-022-BE-01
    In plain words: start-up stops with the list of open settings.
    @dependencies none
    Class RTM: US-SEC01-022 | ST-SEC01-022-BE-01 | no contract
    """

    def __init__(self, problems: list[str]) -> None:
        self.problems = list(problems)
        super().__init__("production profile is open: " + "; ".join(self.problems))
