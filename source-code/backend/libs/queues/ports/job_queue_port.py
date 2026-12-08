"""
@file     libs/queues/ports/job_queue_port.py
@module   Input handling
@description
  Port of the job queue: what the application may ask of any queue. A job leaves and enters as JSON with a registered name and schema.
  In plain words: enqueue and dequeue typed jobs; register and parse go through the fixed registry.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/queues/ports/job_queue_port.py
@lld-synced v0.1
@status   built
@story    US-SEC01-012
@subtask  ST-SEC01-012-BE-01
@owasp   A08 AC-SEC-PLT-46
"""
from abc import ABC, abstractmethod

from pydantic import BaseModel

from libs.queues.services.job_names_service import JobNamesService


class JobQueuePort(ABC):
    """
    @class JobQueuePort
    @story US-SEC01-012
    @subtask ST-SEC01-012-BE-01
    @owasp A08 AC-SEC-PLT-46
    In plain words: JSON only, schema from a fixed registry, extra fields refused; a queue adapter fills in
    `_push` and `_pop` and never sees an object, only text.
    @dependencies JobNamesService
    Class RTM: US-SEC01-012 | ST-SEC01-012-BE-01 | no contract | A08 AC-SEC-PLT-46
    """

    def __init__(self, names: JobNamesService | None = None) -> None:
        self._names = names or JobNamesService()

    def register(self, name: str, schema: type[BaseModel]) -> None:
        """Adds a job name and its schema to the registry."""
        self._names.register(name, schema)

    def parse(self, name: str, raw_json: str | bytes) -> BaseModel:
        """Reads one job text through the registry (see JobNamesService.parse)."""
        return self._names.parse(name, raw_json)

    def enqueue(self, name: str, payload: BaseModel) -> None:
        """Checks the payload against the name, turns it into JSON text and hands the text to the queue."""
        self._push(name, self._names.dump(name, payload))

    def dequeue(self) -> tuple[str, BaseModel] | None:
        """Takes the next job text from the queue and reads it through the registry; None when empty."""
        item = self._pop()
        if item is None:
            return None
        name, raw = item
        return name, self._names.parse(name, raw)

    @abstractmethod
    def _push(self, name: str, raw_json: str) -> None:
        """Queue adapter: store one job as JSON text."""

    @abstractmethod
    def _pop(self) -> tuple[str, str] | None:
        """Queue adapter: take the next job as (name, JSON text), or None."""
