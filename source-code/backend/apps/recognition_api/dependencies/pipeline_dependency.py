"""
@file     apps/recognition_api/dependencies/pipeline_dependency.py
@module   Device API: enrolment
@description
  Gives the route its enrolment pipeline. When none is installed the call is refused with 503 and nothing runs.
  In plain words: the route never builds the pipeline itself and never runs without one (fail closed).
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/apps/recognition_api/dependencies/pipeline_dependency.py
@lld-synced v0.1
@status   built
@story    US-API01-001
@subtask  ST-API01-001-BE-06
@contract C-API01-01
"""

from typing import Any, Protocol

from libs.common import ServiceUnavailableException


class EnrollmentPipelinePort(Protocol):
    """What the enrol route needs from the pipeline: one call with the command, one result with the named fields."""

    async def enroll(self, command: Any) -> Any: ...


class VerifyPipelinePort(Protocol):
    """What the verify route needs: one call with the command, one result with the named fields."""

    async def verify(self, command: Any) -> Any: ...


class IdentifyPipelinePort(Protocol):
    """What the identify route needs: one call with the command, one result with the named fields."""

    async def identify(self, command: Any) -> Any: ...


class CompletePipelinePort(Protocol):
    """What the challenge-complete route needs: the token and the new photos in, `{"call", "group_id", "result"}` out (R106)."""

    async def complete(self, tenant_id: str, key_id: str, token: str, photos: tuple[str, ...]) -> dict: ...


class MultiPipelinePort(Protocol):
    """What the identify-multi route needs: one photo in, the entries of every checked face out (R112)."""

    async def identify_many(self, command: Any) -> dict: ...


class LivenessPipelinePort(Protocol):
    """What the standalone live-person route needs: one recorded run with the named fields."""

    async def run_recorded(self, tenant_id: str, key_prefix: str, request_id: str, photos: list[str], ir_image: str | None,
                           challenge_id: str | None) -> dict: ...


class PipelineDependency:
    """
    @class PipelineDependency
    @story US-API01-001
    @subtask ST-API01-001-BE-06
    @contract C-API01-01
    In plain words: built once with the pipelines of the app; `get_enrollment_pipeline()` returns the enrolment pipeline or
    raises 503. Later cards of EPIC-API-02 and 03 add the verify and liveness pipelines the same way.
    @dependencies none
    Class RTM: US-API01-001 | ST-API01-001-BE-06 | C-API01-01
    """

    def __init__(self, enrollment: EnrollmentPipelinePort | None = None, verify: VerifyPipelinePort | None = None,
                 identify: IdentifyPipelinePort | None = None, liveness: LivenessPipelinePort | None = None, complete: CompletePipelinePort | None = None,
                 multi: MultiPipelinePort | None = None) -> None:
        self._enrollment, self._verify, self._identify, self._liveness = enrollment, verify, identify, liveness
        self._complete, self._multi = complete, multi

    def get_enrollment_pipeline(self) -> EnrollmentPipelinePort:
        """
        @method PipelineDependency.get_enrollment_pipeline
        @story US-API01-001
        """
        if self._enrollment is None:
            raise ServiceUnavailableException()
        return self._enrollment

    def get_verify_pipeline(self) -> VerifyPipelinePort:
        """
        @method PipelineDependency.get_verify_pipeline
        @story US-API02-001
        The verify pipeline, or 503 when none is installed.
        """
        if self._verify is None:
            raise ServiceUnavailableException()
        return self._verify

    def get_identify_pipeline(self) -> IdentifyPipelinePort:
        """
        @method PipelineDependency.get_identify_pipeline
        @story US-API02-003
        The identify pipeline, or 503 when none is installed.
        """
        if self._identify is None:
            raise ServiceUnavailableException()
        return self._identify

    def get_liveness_pipeline(self) -> LivenessPipelinePort:
        """
        @method PipelineDependency.get_liveness_pipeline
        @story US-API03-001
        The standalone live-person pipeline, or 503 when none is installed.
        """
        if self._liveness is None:
            raise ServiceUnavailableException()
        return self._liveness

    def get_multi_pipeline(self) -> MultiPipelinePort:
        """
        @method PipelineDependency.get_multi_pipeline
        @story US-API02-019
        The group-photo pipeline, or 503 when none is installed (stand-in parts have no real detector).
        """
        if self._multi is None:
            raise ServiceUnavailableException()
        return self._multi

    def get_complete_pipeline(self) -> CompletePipelinePort:
        """
        @method PipelineDependency.get_complete_pipeline
        @story US-API03-018
        The head-turn completion pipeline, or 503 when none is installed (no real models, or no cache store).
        """
        if self._complete is None:
            raise ServiceUnavailableException()
        return self._complete
