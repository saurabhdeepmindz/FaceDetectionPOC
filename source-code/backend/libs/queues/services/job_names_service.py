"""
@file     libs/queues/services/job_names_service.py
@module   Input handling
@description
  The fixed registry of background job names and their schemas, and the only way a job is read: JSON text, a registered name, a schema that forbids extra fields.
  In plain words: queue jobs are plain JSON with a schema; no pickle, no object types, no unknown fields.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/queues/services/job_names_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-012
@subtask  ST-SEC01-012-BE-01
@owasp   A08 AC-SEC-PLT-46
"""
import json
import re
from typing import Any

from pydantic import BaseModel, ValidationError

JOB_NAME = re.compile(r"[a-z][a-z0-9_.-]{2,63}\Z")
MAX_JOB_BYTES = 1024 * 1024
MAX_DEPTH = 20


class JobRejectedError(ValueError):
    """A job that was refused. The text is fixed; it never carries the payload."""

    def __init__(self, reason: str) -> None:
        super().__init__(reason)
        self.reason = reason


class JobNamesService:
    """
    @class JobNamesService
    @story US-SEC01-012
    @subtask ST-SEC01-012-BE-01
    @owasp A08 AC-SEC-PLT-46
    In plain words: a job is read with `json.loads` only (never `pickle`); its name must be in the registry
    and its fields must match the registered schema exactly.
    @dependencies pydantic
    Class RTM: US-SEC01-012 | ST-SEC01-012-BE-01 | no contract | A08 AC-SEC-PLT-46
    """

    def __init__(self) -> None:
        self._registry: dict[str, type[BaseModel]] = {}

    def register(self, name: str, schema: type[BaseModel]) -> None:
        """
        @method JobNamesService.register
        @story US-SEC01-012
        Adds one job name at start-up. The name is lower case words; the schema is a pydantic model that
        forbids extra fields. A name is never changed once set.
        """
        if not isinstance(name, str) or not JOB_NAME.match(name):
            raise JobRejectedError("job name format")
        if not (isinstance(schema, type) and issubclass(schema, BaseModel)):
            raise JobRejectedError("schema must be a pydantic model")
        if schema.model_config.get("extra") != "forbid":
            raise JobRejectedError("schema must forbid extra fields")
        if name in self._registry:
            raise JobRejectedError("job name already registered")
        self._registry[name] = schema

    def names(self) -> list[str]:
        """The registered job names, sorted."""
        return sorted(self._registry)

    def parse(self, name: str, raw_json: str | bytes) -> BaseModel:
        """
        @method JobNamesService.parse
        @story US-SEC01-012
        Returns the validated payload. Refuses an unknown name, input that is not JSON text, a JSON value that
        is not an object, repeated keys, NaN or Infinity, nesting deeper than 20, text above 1 MiB, and any
        field the schema does not name.
        """
        schema = self._registry.get(name) if isinstance(name, str) else None
        if schema is None:
            raise JobRejectedError("unknown job name")
        if not isinstance(raw_json, (str, bytes)) or len(raw_json) > MAX_JOB_BYTES:
            raise JobRejectedError("payload type or size")
        try:
            data = json.loads(raw_json, object_pairs_hook=self._no_repeats, parse_constant=self._no_constants)
        except (ValueError, RecursionError, UnicodeDecodeError):
            raise JobRejectedError("payload is not plain JSON") from None
        if not isinstance(data, dict) or self._depth(data) > MAX_DEPTH:
            raise JobRejectedError("payload shape")
        try:
            return schema.model_validate(data, strict=True)
        except ValidationError:
            raise JobRejectedError("payload does not match the schema") from None

    def dump(self, name: str, payload: BaseModel) -> str:
        """JSON text of a payload for the queue; the payload must be an instance of the registered schema."""
        schema = self._registry.get(name) if isinstance(name, str) else None
        if schema is None or not isinstance(payload, schema):
            raise JobRejectedError("payload does not match the job name")
        return payload.model_dump_json()

    @staticmethod
    def _no_repeats(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
        seen: dict[str, Any] = {}
        for key, value in pairs:
            if key in seen:
                raise ValueError("repeated key")
            seen[key] = value
        return seen

    @staticmethod
    def _no_constants(_: str) -> Any:
        raise ValueError("not plain JSON")

    @classmethod
    def _depth(cls, value: Any, level: int = 1) -> int:
        if level > MAX_DEPTH:
            return level
        if isinstance(value, dict):
            return max([cls._depth(v, level + 1) for v in value.values()] or [level])
        if isinstance(value, list):
            return max([cls._depth(v, level + 1) for v in value] or [level])
        return level
