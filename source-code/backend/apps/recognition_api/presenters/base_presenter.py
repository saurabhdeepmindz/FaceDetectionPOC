"""
@file     apps/recognition_api/presenters/base_presenter.py
@module   Audit and logging
@description
  Builds a reply from a model: only the listed fields, then sensitive fields left out at any depth.
  In plain words: a reply carries what the route lists and never a secret, hash, token or face template.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/recognition_api/presenters/base_presenter.py
@lld-synced v0.1
@status   built
@story    US-SEC01-017
@subtask  ST-SEC01-017-BE-03
"""
from collections.abc import Iterable, Mapping
from typing import Any

from libs.common import SensitiveFieldPolicy


class BasePresenter:
    """
    @class BasePresenter
    @story US-SEC01-017
    @subtask ST-SEC01-017-BE-03
    @owasp A02 AC-SEC-PLT-09
    In plain words: returns only listed fields, then drops the sensitive ones.
    @dependencies SensitiveFieldPolicy
    Class RTM: US-SEC01-017 | ST-SEC01-017-BE-03 | no contract | A02 AC-SEC-PLT-09
    """

    def __init__(self, policy: SensitiveFieldPolicy | None = None) -> None:
        self._policy = policy or SensitiveFieldPolicy()

    def present(self, model: Any, allowed_fields: Iterable[str]) -> dict:
        """
        @method BasePresenter.present
        @story US-SEC01-017
        A mapping or object in; a new dict out with the allowed fields that exist, sensitive ones removed.
        """
        picked = {name: self._read(model, name) for name in allowed_fields if self._has(model, name)}
        return self._policy.strip(picked, drop=True)

    def present_many(self, models: Iterable[Any], allowed_fields: Iterable[str]) -> list[dict]:
        """
        @method BasePresenter.present_many
        @story US-SEC01-017
        Same as `present` for each item of a list.
        """
        fields = tuple(allowed_fields)
        return [self.present(model, fields) for model in models]

    @staticmethod
    def _has(model: Any, name: str) -> bool:
        return name in model if isinstance(model, Mapping) else hasattr(model, name)

    @staticmethod
    def _read(model: Any, name: str) -> Any:
        return model[name] if isinstance(model, Mapping) else getattr(model, name)
